"""Check new decision numbers against a Git base, optionally staging safe fixes."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys


NUMBERED = re.compile(r"([0-9]{4,})-(.+)\.md")
# Inline links and reference definitions, including angle-bracket destinations.
LINK_START = re.compile(rb"(?:\]\(|^[ \t]{0,3}\[[^\]\r\n]+\]:)\s*<?\Z", re.MULTILINE)


def git(*args):
    return subprocess.check_output(["git", *args])


def records(revision, directory):
    """Map direct children to their Git modes and object IDs without reading bodies."""
    entries = git("--literal-pathspecs", "ls-tree", "-z", revision, "--", f"{directory}/")
    result = {}
    for entry in entries.split(b"\0"):
        if not entry:
            continue
        metadata, name = entry.split(b"\t", 1)
        path = Path(os.fsdecode(name))
        if NUMBERED.fullmatch(path.name):
            result[path] = metadata
    return result


def number(path):
    return int(path.name.split("-", 1)[0])


def plan(base, common, head):
    # Only the merge base tells us what the PR introduced. The current base tip
    # supplies the published numbers, including those merged since the fork.
    added = head.keys() - common.keys()
    for path in sorted(added):
        if path in base:
            raise ValueError(f"Both branches added {path}. Resolve the filename manually.")
        if not head[path].startswith(b"100"):
            raise ValueError(f"Not a regular decision file: {path}")

    occupied = {number(path) for path in base}
    high = max(occupied, default=0)
    moves = {}
    previous = -1
    for path in sorted(added, key=lambda p: (number(p), p.name)):
        current = number(path)
        # Both published and intra-PR collisions must advance past the published range.
        target = current
        if current in occupied or current <= previous:
            target = max(high, previous) + 1
        if target != current:
            slug = path.name.split("-", 1)[1]
            moves[path] = path.with_name(f"{target:04d}-{slug}")
        previous = target

    if moves and any(head.get(path) != metadata for path, metadata in common.items()):
        raise ValueError("This PR also changes published decisions. Resolve numbering manually.")
    return moves


def reference_edits(common, moves):
    """Update complete filenames in PR-added Markdown text, never bare numbers."""
    names = {os.fsencode(src.name): os.fsencode(dst.name) for src, dst in moves.items()}
    alternatives = b"|".join(map(re.escape, names))
    pattern = re.compile(rb"(?<![\w.-])(?:" + alternatives + rb")(?![\w-]|\.\w)")
    changes = git("diff", "--no-renames", "--name-status", "-z", "--diff-filter=AM",
                  common, "HEAD", "--", "*.md", "*.mdx").split(b"\0")
    edits = {}
    for status, raw_path in zip(changes[::2], changes[1::2]):
        path = Path(os.fsdecode(raw_path))
        if path.is_symlink() or not path.is_file():
            continue
        data = path.read_bytes()
        if not pattern.search(data):
            continue

        def replace(match):
            text = match.string
            line_start = text.rfind(b"\n", 0, match.start()) + 1
            prefix = re.split(rb"[\s`\[\]()<>'\"]", text[line_start:match.start()])[-1]
            # A Markdown destination can start on the previous line.
            start = text.rfind(b"\n", 0, max(0, line_start - 1)) + 1
            is_link = LINK_START.search(text, start, match.start() - len(prefix))
            if is_link or prefix.endswith(b"/"):
                linked = Path(os.fsdecode(prefix + match[0]).lstrip("/"))
                parent = Path(".") if prefix.startswith(b"/") else path.parent
                target = Path(os.path.normpath(parent / linked))
                if target in moves or (not is_link and linked in moves):
                    return names[match[0]]
                # A sibling link outside the store isn't a decision reference.
                if is_link and target.parent == path.parent:
                    return match[0]
                raise ValueError(f"Ambiguous link in {path}: {os.fsdecode(prefix + match[0])}")
            return names[match[0]]

        updated = pattern.sub(replace, data)
        if updated == data:
            continue
        if status == b"M":
            before = git("show", f"{common}:{path}")
            if pattern.sub(replace, before) != before:
                raise ValueError(f"A reference in {path} predates the PR. Resolve it manually.")
        edits[path] = updated
    return edits


def apply(common, moves):
    if git("status", "--porcelain", "--untracked-files=no"):
        raise ValueError("Commit or stash tracked changes before using --fix.")
    for src, dst in moves.items():
        if not src.is_file() or src.is_symlink() or (dst not in moves and os.path.lexists(dst)):
            raise ValueError(f"Cannot safely move {src} to {dst}.")
    edits = reference_edits(common, moves)
    for path, data in edits.items():
        path.write_bytes(data)
        git("--literal-pathspecs", "add", "--", str(path))
    # Move higher numbers first in case a destination is another record's source.
    for src, dst in reversed(list(moves.items())):
        git("mv", "--", str(src), str(dst))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="origin/main", help="base branch or commit")
    parser.add_argument("--directory", type=Path, default=Path("docs/decisions"))
    parser.add_argument("--fix", action="store_true", help="rename files and stage changes")
    args = parser.parse_args()
    directory = args.directory
    if directory.is_absolute() or ".." in directory.parts or directory == Path("."):
        parser.error("--directory must be a repository-relative subdirectory")
    if git("rev-parse", "--show-prefix").strip():
        parser.error("run from the repository root")
    base = git("rev-parse", "--verify", "--end-of-options", f"{args.base}^{{commit}}").strip().decode()
    common = git("merge-base", base, "HEAD").strip().decode()
    moves = plan(records(base, directory), records(common, directory), records("HEAD", directory))
    if not moves:
        print("No decision numbering conflicts.")
        return 0
    for src, dst in moves.items():
        print(f"{src} -> {dst}")
    if not args.fix:
        print("Resolve these conflicts manually or rerun with --fix on the PR branch.")
        return 1
    apply(common, moves)
    print("Renumbering staged. Review with git diff --cached before committing.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Decision numbering failed: {error}")
