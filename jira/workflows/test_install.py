"""Offline Jira REST v3 fixtures. There is no real HTTP transport in these tests."""

import contextlib
import io
import json
import unittest
from unittest.mock import patch
import uuid

if __package__:
    from . import install
else:
    import install


SITE = "https://sandbox.atlassian.net"
ARGS = ["--site", SITE, "--project", "DEMO"]
GLOBAL = {"type": "GLOBAL"}
PROJECT = {"type": "PROJECT", "project": {"id": "42"}}
CREATE = "workflows/create"
VALIDATE = CREATE + "/validation"


def page(rows, start=0, total=None):
    total = len(rows) if total is None else total
    return {"startAt": start, "values": rows, "total": total, "isLast": start + len(rows) == total}


def fixture(scope=GLOBAL):
    # Jira's response references need not equal either the submitted UUIDs or the status IDs.
    names = ["Human Needed", "Not Ready", "Ready", "In Progress", "Review", "Done"]
    categories = ["TODO"] * 3 + ["IN_PROGRESS"] * 2 + ["DONE"]
    statuses = [{"name": name, "id": str(i + 100), "scope": scope, "statusCategory": categories[i],
                 "statusReference": f"ref{i}"} for i, name in enumerate(names)]
    nodes = [{"statusReference": s["statusReference"], "properties": {}} for s in statuses]
    transitions = [{"name": name, "id": str(i + 1), "type": "GLOBAL", "toStatusReference": f"ref{i}",
                    "actions": [], "validators": [], "triggers": [], "links": [], "properties": {}}
                   for i, name in enumerate(names)]
    transitions.append(dict(transitions[0], type="INITIAL", name="Create", id="99"))
    workflow = {"id": "workflow-id", "scope": scope, "name": "DRJR six-state workflow",
                "statuses": nodes, "transitions": transitions}
    return {"workflows": [workflow], "statuses": statuses}


class FakeJira:
    host = "sandbox.atlassian.net"

    def __init__(self, scope=GLOBAL):
        project = {"key": "DEMO", "id": "42", "style": "classic" if scope == GLOBAL else "next-gen",
                   "issueTypes": [{"id": "8", "name": "Epic"}, {"id": "9", "name": "Task"}]}
        permissions = {"ADMINISTER": {"havePermission": scope == GLOBAL},
                       "ADMINISTER_PROJECTS": {"havePermission": True}}
        self.responses = {"project/DEMO": project, "project/42": project,
                          "mypermissions": {"permissions": permissions},
                          "statuses/search": [page([])], "workflows/search": [page([])],
                          VALIDATE: {"errors": []}, CREATE: fixture(scope)}
        self.calls = []

    def request(self, path, **kwargs):
        self.calls.append((path, kwargs))
        response = self.responses[path]
        if isinstance(response, Exception):
            raise response
        if isinstance(response, list):
            return response.pop(0)
        return response

    def existing(self):
        result = self.responses[CREATE]
        self.responses["statuses/search"] = [page(result["statuses"])]
        self.responses["workflows/search"] = [dict(page(result["workflows"]), statuses=result["statuses"])]
        return result["workflows"][0]

    def posts(self):
        return [path for path, kwargs in self.calls if "body" in kwargs]


class InstallationTests(unittest.TestCase):
    def setUp(self):
        http = patch.object(install.http.client, "HTTPSConnection")
        self.connection = http.start()
        self.addCleanup(http.stop)
        env = patch.object(install, "os")
        env.start().environ = {"JIRA_EMAIL": "fake@example.org", "JIRA_API_TOKEN": "not-a-real-token"}
        self.addCleanup(env.stop)

    def run_cli(self, api, args, expected):
        log = io.StringIO()
        with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
            if api:
                with patch.object(install, "Jira", return_value=api):
                    code = install.main(args)
            else:
                code = install.main(args)
        self.assertEqual(code, expected, log.getvalue())
        self.assertNotIn("not-a-real-token", log.getvalue())
        return log.getvalue()

    def test_reference_mapping(self):
        spec = install.definition()
        self.assertEqual({s["key"]: s["name"] for s in spec["states"]}, {
            "needs-planning": "Human Needed", "blocked": "Not Ready", "ready": "Ready",
            "implementing": "In Progress", "in-review": "Review", "done": "Done"})

    def test_default_and_explicit_preview_only_validate(self):
        for flags in ([], ["--dry-run"]):
            api = FakeJira()
            message = self.run_cli(api, ARGS + flags, 0)
            self.assertIn("Dry run validated", message)
            self.assertIn("Resolution", message)
            self.assertEqual(api.posts(), [VALIDATE])
            plan = api.calls[-1][1]["body"]["payload"]
            self.assertEqual(plan["scope"], GLOBAL)
            self.assertEqual(len(plan["workflows"]), 1)
            self.assertNotIn("projectId", dict(api.calls)["statuses/search"])
            self.assertNotIn("projectId", dict(api.calls)["workflows/search"])

    def test_team_admin_apply_reuses_id_and_submits_exact_validated_payload_once(self):
        api = FakeJira(PROJECT)
        api.responses["statuses/search"] = [page([api.responses[CREATE]["statuses"][-1]])]
        self.run_cli(api, ["--site", SITE, "--project", "42", "--apply"], 0)
        self.assertEqual(api.posts(), [VALIDATE, CREATE])
        calls = dict(api.calls)
        self.assertEqual(calls["statuses/search"]["projectId"], "42")
        plan = calls[CREATE]["body"]
        self.assertEqual(calls[VALIDATE]["body"], {"payload": plan, "validationOptions": {"levels": ["ERROR", "WARNING"]}})
        self.assertEqual(plan["scope"], PROJECT)
        self.assertEqual(plan["statuses"][-1]["id"], "105")
        for row in plan["statuses"][:-1]:
            self.assertNotIn("id", row)
            uuid.UUID(row["statusReference"])
        names = {s["statusReference"]: s["name"] for s in plan["statuses"]}
        transitions = plan["workflows"][0]["transitions"]
        self.assertEqual(len({t["id"] for t in transitions}), 7)
        self.assertEqual([names[t["toStatusReference"]] for t in transitions if t["type"] == "INITIAL"], ["Human Needed"])
        self.assertCountEqual([names[t["toStatusReference"]] for t in transitions if t["type"] == "GLOBAL"], names.values())

    def test_matching_workflow_on_second_page_never_writes(self):
        for scope in (GLOBAL, PROJECT):
            api = FakeJira(scope)
            workflow = api.existing()
            workflow["transitions"].reverse()
            rows = api.responses[CREATE]["statuses"]
            api.responses["statuses/search"] = [page(rows[:4], 0, 6), page(rows[4:], 4, 6)]
            other = dict(workflow, id="other", name=workflow["name"] + " copy")
            api.responses["workflows/search"] = [dict(page([other], 0, 2), nextPage="https://untrusted.invalid"),
                                                dict(page([workflow], 1, 2), statuses=rows)]
            self.assertIn("no changes", self.run_cli(api, ARGS + ["--apply"], 0))
            self.assertEqual(api.posts(), [])
            self.assertEqual([kw["startAt"] for _, kw in api.calls if "startAt" in kw], [0, 4, 0, 1])

    def test_project_mismatch_missing_type_and_insufficient_visibility(self):
        for change in ({"key": "OLD"}, {"style": None}, {"issueTypes": []}, {"archived": True}, {}):
            api = FakeJira()
            api.responses["project/DEMO"].update(change)
            if not change:
                api.responses["mypermissions"]["permissions"]["ADMINISTER"]["havePermission"] = False
            self.run_cli(api, ARGS + ["--apply"], 1)
            self.assertEqual(api.posts(), [])

    def test_bad_inventory_or_pagination_stops_before_validation(self):
        row = fixture()["statuses"][0]
        for pages in ([page([dict(row, statusCategory="DONE")])], [page([dict(row, name="human needed")])],
                      [page([dict(row, scope=PROJECT)])], [page([row, dict(row, id="99")])],
                      [page([row], 0, 2), page([row], 1, 2)], [page([], 0, 10)],
                      [dict(page([row], 0, 3), isLast=True)], [page([row], 0, 2), page([row], 0, 2)],
                      [page([row], 0, 2), page([dict(row, id="99")], 1, 3)], [{}]):
            api = FakeJira()
            api.responses["statuses/search"] = pages
            self.run_cli(api, ARGS + ["--apply"], 1)
            self.assertEqual(api.posts(), [])

    def test_workflow_drift_or_duplicates_never_overwrite(self):
        for change in (lambda w: w["transitions"].pop(), lambda w: w.pop("transitions"),
                       lambda w: w["transitions"][0].update(type="DIRECTED"),
                       lambda w: w["transitions"][1].update(id="1"),
                       lambda w: w["transitions"][-1].update(toStatusReference="ref1"),
                       lambda w: w["transitions"][1].update(conditions={"type": "AND"}),
                       lambda w: w["statuses"][0].update(properties={"jira.issue.editable": "false"}),
                       lambda w: w.update(taskId="pending"), lambda w: w.update(name=w["name"].lower()),
                       lambda w: w["statuses"].pop(), None):
            api = FakeJira()
            workflow = api.existing()
            if change:
                change(workflow)
            else:
                api.responses["workflows/search"] = [dict(page([workflow, dict(workflow, id="copy")]),
                                                         statuses=api.responses[CREATE]["statuses"])]
            self.run_cli(api, ARGS + ["--apply"], 1)
            self.assertEqual(api.posts(), [])

    def test_warning_failure_or_unknown_validation_result_blocks_create(self):
        for result in ({"errors": [{"level": "WARNING"}]}, {"errors": ["not-a-real-token"]}, {}, TimeoutError()):
            api = FakeJira()
            api.responses[VALIDATE] = result
            self.run_cli(api, ARGS + ["--apply"], 1)
            self.assertEqual(api.posts(), [VALIDATE])

    def test_uncertain_create_never_replays(self):
        mismatch = fixture()
        mismatch["statuses"][1]["statusCategory"] = "DONE"
        for result in (TimeoutError("not-a-real-token"), {}, mismatch):
            api = FakeJira()
            api.responses[CREATE] = result
            self.assertIn("Create unconfirmed", self.run_cli(api, ARGS + ["--apply"], 1))
            self.assertEqual(api.posts(), [VALIDATE, CREATE])

    def test_invalid_origins_and_flags_never_reach_transport(self):
        for site in ("http://tenant.atlassian.net", SITE + ".example.org", SITE + "?token=not-a-real-token",
                     "https://user:pass@tenant.atlassian.net", SITE + "/rest", SITE + ":443"):
            self.run_cli(None, ["--site", site, "--project", "DEMO"], 1)
        for flags in (["--apply", "--dry-run"], ["--app"], ["--token", "not-a-real-token"]):
            log = io.StringIO()
            with contextlib.redirect_stderr(log), self.assertRaises(SystemExit):
                install.main(ARGS + flags)
            self.assertNotIn("not-a-real-token", log.getvalue())
        self.connection.assert_not_called()

    def test_wire_requests_stop_after_create_rate_limit(self):
        conn = self.connection.return_value
        data = FakeJira().responses
        response = conn.getresponse.return_value
        response.read.side_effect = [json.dumps(row).encode() for row in (
            data["project/DEMO"], data["mypermissions"], page([]), page([]), data[VALIDATE])]

        def reply():
            response.status = 429 if conn.request.call_count == 6 else 200
            return response

        conn.getresponse.side_effect = reply
        message = self.run_cli(None, ARGS + ["--apply"], 1)
        self.assertIn("Create unconfirmed", message)
        requests = conn.request.call_args_list
        self.assertEqual([req.args[0] for req in requests], ["GET"] * 4 + ["POST"] * 2)
        self.assertEqual(requests[-2].args[1], "/rest/api/3/workflows/create/validation")
        self.assertEqual(requests[-1].args[1], "/rest/api/3/workflows/create")
        self.assertEqual(json.loads(requests[-2].args[2])["payload"], json.loads(requests[-1].args[2]))

    def test_redirect_rate_limit_and_server_errors_not_followed_or_retried(self):
        for status in (301, 307, 401, 403, 429, 503):
            self.connection.reset_mock()
            conn = self.connection.return_value
            response = conn.getresponse.return_value
            response.status = status
            response.read.return_value = json.dumps({"message": "not-a-real-token"}).encode()
            self.assertIn(f"HTTP {status}", self.run_cli(None, ARGS + ["--apply"], 1))
            self.connection.assert_called_once_with("sandbox.atlassian.net", timeout=30)
            conn.request.assert_called_once()
            response.read.assert_not_called()
            conn.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
