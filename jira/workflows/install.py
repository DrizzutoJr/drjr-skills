#!/usr/bin/env python3
"""Validate or create the optional reference workflow. Never associate it."""

import argparse
import base64
import http.client
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import urlencode
import uuid


class Stop(Exception):
    """Only safe, locally generated messages may be displayed."""


def require(condition, message="Incomplete or inconsistent Jira data; check visibility."):
    if not condition:
        raise Stop(message)


def numeric(value):
    return isinstance(value, str) and re.fullmatch(r"[1-9][0-9]*", value)


def definition():
    spec = json.loads(Path(__file__).with_name("reference.json").read_text(encoding="utf-8"))
    states = spec["states"]
    require(spec["issueTypes"] == ["Epic", "Task"] and spec["transitions"] == "GLOBAL"
            and spec["initial"] == "needs-planning"
            and {s["key"] for s in states} == {"needs-planning", "blocked", "ready",
                                                "implementing", "in-review", "done"}
            and len(states) == len({s["name"].casefold() for s in states}) == 6
            and all(s["statusCategory"] in ("TODO", "IN_PROGRESS", "DONE") for s in states)
            and all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 _-]*", name)
                    for name in [spec["name"], *(s["name"] for s in states)]),
            "Invalid six-state reference.json.")
    return spec


class Jira:
    def __init__(self, site):
        # Only direct TLS connections to a Jira Cloud tenant. No redirects or retries.
        match = re.fullmatch(r"https://([a-z0-9][a-z0-9-]{0,62}\.atlassian\.net)/?", site)
        require(match, "Use the exact https://tenant.atlassian.net origin.")
        self.host = match[1]
        email = os.environ.get("JIRA_EMAIL")
        token = os.environ.get("JIRA_API_TOKEN")
        require(email and token, "Set JIRA_EMAIL and JIRA_API_TOKEN via your environment.")
        auth = base64.b64encode(f"{email}:{token}".encode()).decode("ascii")
        self.headers = {"Authorization": "Basic " + auth, "Accept": "application/json",
                        "Content-Type": "application/json"}

    def request(self, path, *, body=None, **params):
        url = "/rest/api/3/" + path
        if params:
            url += "?" + urlencode(params)
        conn = http.client.HTTPSConnection(self.host, timeout=30)
        try:
            data = None if body is None else json.dumps(body).encode()
            conn.request("GET" if data is None else "POST", url, data, self.headers)
            response = conn.getresponse()
            require(response.status == 200, f"{path}: HTTP {response.status}; request not retried.")
            result = json.loads(response.read())
            require(isinstance(result, dict))
            return result
        finally:
            conn.close()


def pages(api, path, **params):
    # Compute offsets ourselves; never send credentials to a returned nextPage URL.
    offset, total, seen = 0, None, set()
    while True:
        page = api.request(path, startAt=offset, maxResults=50, **params)
        if total is None:
            total = page["total"]
        values = page["values"]
        require(type(total) is int and page["total"] == total and page["startAt"] == offset
                and isinstance(values, list) and (values or total == 0),
                "Incomplete or changing search results.")
        offset += len(values)
        require(offset <= total and page["isLast"] is (offset == total)
                and not (page["isLast"] and page.get("nextPage")),
                "Inconsistent search pagination.")
        for item in values:
            require(isinstance(item["id"], str) and item["id"] and item["id"] not in seen
                    and item["name"].strip(), "Missing or duplicate search result identity.")
            seen.add(item["id"])
        yield page
        if page["isLast"]:
            return


def resolve(api, project, spec):
    require(numeric(project) or re.fullmatch(r"[A-Z][A-Z0-9_]*", project),
            "Specify a current uppercase project key or numeric ID.")
    info = api.request("project/" + project, expand="issueTypes")
    pid = info["id"]
    require(numeric(pid) and re.fullmatch(r"[A-Z][A-Z0-9_]*", info["key"])
            and project in (pid, info["key"]) and not info.get("archived"),
            "Project is archived or identity differs; don't use aliases or old keys.")
    style = info["style"]
    require(style in ("classic", "next-gen"), "Cannot establish project style.")
    scope = {"type": "GLOBAL"} if style == "classic" else {"type": "PROJECT", "project": {"id": pid}}
    print(f"Project {info['key']} ({pid}), {style}, workflow scope {scope['type']}")
    ids = set()
    for name in spec["issueTypes"]:
        types = [t for t in info["issueTypes"] if t["name"].casefold() == name.casefold()]
        require(len(types) == 1 and types[0]["name"] == name and numeric(types[0]["id"])
                and not types[0].get("subtask") and types[0]["id"] not in ids,
                f"Expected one visible {name} type; use the manual path.")
        ids.add(types[0]["id"])
    permissions = api.request("mypermissions", projectId=pid,
                              permissions="ADMINISTER,ADMINISTER_PROJECTS")["permissions"]
    require(permissions["ADMINISTER"]["havePermission"] is True or
            (style == "next-gen" and permissions["ADMINISTER_PROJECTS"]["havePermission"] is True),
            "Cannot establish admin visibility for this scope.")
    return scope


def same_scope(item, scope):
    actual = item["scope"]
    if actual["type"] == "GLOBAL":
        require(actual.get("project") is None)
        return scope["type"] == "GLOBAL"
    require(actual["type"] == "PROJECT" and numeric(actual["project"]["id"]))
    return scope["type"] == "PROJECT" and actual["project"]["id"] == scope["project"]["id"]


def discover(api, scope, spec):
    params = {"projectId": scope["project"]["id"]} if scope["type"] == "PROJECT" else {}
    wanted = {s["name"].casefold(): s for s in spec["states"]}
    existing = {}
    for page in pages(api, "statuses/search", **params):
        for row in page["values"]:
            require(same_scope(row, scope) and numeric(row["id"]), "Unexpected status scope or ID.")
            state = wanted.get(row["name"].strip().casefold())
            if state:
                name = state["name"]
                require(name not in existing and row["name"] == name
                        and row["statusCategory"] == state["statusCategory"],
                        f"Duplicate, spelling or category conflict for {name}; resolve manually.")
                existing[name] = row["id"]

    # projectId would filter by association and could hide an unassociated workflow.
    found = None
    for page in pages(api, "workflows/search", queryString=spec["name"], expand="values.transitions"):
        for row in page["values"]:
            if row["name"].strip().casefold() == spec["name"].casefold() and same_scope(row, scope):
                require(not found and row["name"] == spec["name"],
                        "Ambiguous workflow name; resolve manually.")
                found = row, page["statuses"]
    return existing, found


def payload(scope, spec, existing):
    statuses, nodes, transitions = [], [], []
    for i, state in enumerate(spec["states"], 1):
        name = state["name"]
        ref = existing.get(name) or str(uuid.uuid4())
        status = {"name": name, "statusCategory": state["statusCategory"], "statusReference": ref}
        if name in existing:
            status["id"] = existing[name]
        statuses.append(status)
        nodes.append({"statusReference": ref, "layout": {"x": i * 220, "y": 0}, "properties": {}})
        transition = {"type": spec["transitions"], "name": name, "id": str(i * 10 + 1),
                      "toStatusReference": ref, "links": [], "actions": [], "triggers": [],
                      "validators": [], "properties": {}, "description": ""}
        if state["key"] == spec["initial"]:
            transitions.insert(0, dict(transition, type="INITIAL", name="Create", id="1"))
        transitions.append(transition)
    workflow = {"name": spec["name"], "description": "Shared reference for Epic and Task",
                "startPointLayout": {"x": 0, "y": 0}, "statuses": nodes, "transitions": transitions}
    return {"scope": scope, "statuses": statuses, "workflows": [workflow]}


def verify(plan, workflow, statuses):
    """Compare the graph by status identity, not Jira's page-local references or layout."""
    drift = "Workflow differs or is incomplete. Review manually; no overwrite."
    expected = plan["workflows"][0]
    require(workflow["name"] == expected["name"] and workflow["id"] and not workflow.get("taskId")
            and same_scope(workflow, plan["scope"]), drift)
    refs = {s["statusReference"]: s for s in statuses}
    require(len(refs) == len(statuses) and len(workflow["statuses"]) == len(plan["statuses"]), drift)
    wanted = {s["name"]: s for s in plan["statuses"]}
    actual = {}
    for node in workflow["statuses"]:
        ref = node["statusReference"]
        row = refs[ref]
        state = wanted.get(row["name"])
        require(ref and state and numeric(row["id"]) and same_scope(row, plan["scope"])
                and state.get("id", row["id"]) == row["id"]
                and state["statusCategory"] == row["statusCategory"]
                and not node.get("deprecated") and not node.get("approvalConfiguration")
                and node["properties"] == {}, drift)
        actual[ref] = row["name"]
    require(set(actual.values()) == set(wanted) and len({refs[r]["id"] for r in actual}) == len(wanted), drift)

    def edges(graph, names):
        result, ids = [], set()
        for edge in graph["transitions"]:
            require(isinstance(edge["id"], str) and edge["id"] and edge["id"] not in ids, drift)
            ids.add(edge["id"])
            require(edge["links"] == edge["validators"] == edge["triggers"] == edge["actions"] == []
                    and edge["properties"] == {} and not edge.get("conditions")
                    and not edge.get("transitionScreen") and not edge.get("customIssueEventId"), drift)
            result.append((edge["type"], edge["name"], names[edge["toStatusReference"]]))
        return sorted(result)

    names = {s["statusReference"]: s["name"] for s in plan["statuses"]}
    require(edges(workflow, actual) == edges(expected, names), drift)


def install(api, project, apply):
    spec = definition()
    scope = resolve(api, project, spec)
    existing, found = discover(api, scope, spec)
    plan = payload(scope, spec, existing)
    initial = next(s["name"] for s in spec["states"] if s["key"] == spec["initial"])
    print(f"Workflow: {spec['name']} (Epic and Task); initial: {initial}; all destinations global.")
    if found:
        require(len(existing) == len(spec["states"]), "Workflow and status inventory disagree.")
        verify(plan, *found)
        print("Matching workflow exists; no changes. Association was not checked.")
        return
    for status in plan["statuses"]:
        action = "reuse ID " + status["id"] if "id" in status else "create"
        print(f"  {status['name']} ({status['statusCategory']}): {action}")
    result = api.request("workflows/create/validation", body={
        "payload": plan, "validationOptions": {"levels": ["ERROR", "WARNING"]}})
    require(result == {"errors": []}, "Validation failed or returned warnings/unknown results; check Jira manually.")
    if not apply:
        print("Dry run validated. No changes; use --apply only after reviewing the plan.")
        return
    try:
        created = api.request("workflows/create", body=plan)
        require(len(created["workflows"]) == 1)
        verify(plan, created["workflows"][0], created["statuses"])
    except (Exception, KeyboardInterrupt) as exc:
        detail = str(exc) + " " if isinstance(exc, Stop) else ""
        raise Stop(detail + "Create unconfirmed; check Jira and dry-run before retrying. No automatic replay.") from None
    print("Created and verified the workflow response. No association or migration requested.")


class Parser(argparse.ArgumentParser):
    def error(self, message):
        super().error("Invalid arguments. See --help; credentials belong only in the environment.")


def main(argv=None):
    parser = Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--site", required=True, help="https://tenant.atlassian.net")
    parser.add_argument("--project", required=True, help="current project key or numeric ID")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="read and validate only (default)")
    mode.add_argument("--apply", action="store_true", help="create once if missing and valid")
    args = parser.parse_args(argv)
    try:
        print("APPLY" if args.apply else "DRY RUN")
        api = Jira(args.site)
        print("Site:", api.host)
        install(api, args.project, args.apply)
    except Stop as exc:
        print("Stopped:", exc, file=sys.stderr)
        return 1
    except (OSError, http.client.HTTPException, ValueError, TypeError, LookupError, AttributeError, RecursionError):
        print("Stopped: transport error or incomplete JSON. Verify access and schema; no retry.", file=sys.stderr)
        return 1
    print("""Manual steps before use (see jira/workflows/README.md):
- Check shared schemes and existing work; plan status mapping and rollback before publishing.
- Set Resolution on Done and clear it on all exits; verify automatic behavior where managed.
- Associate with Epic and Task only: isolated company scheme or team project editor.
- Map all six board statuses (Done rightmost). Check each type's initial status, transitions,
  Resolution on completion/reopening and GET /rest/api/3/project/{id}/statuses.""")
    return 0


if __name__ == "__main__":
    sys.exit(main())
