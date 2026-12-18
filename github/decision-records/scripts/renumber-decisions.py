"""Check new decision numbers against a Git base, optionally staging safe fixes."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys


NUMBERED = re.compile(r"([0-9]{4,})-(.+)\.md")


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
        # Preserve gaps unless a collision forces this record or a successor up.
        target = max(current, previous + 1)
        if target in occupied:
            target = high + 1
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
        before = git("show", f"{common}:{path}") if status == b"M" else b""
        if pattern.search(before):
            raise ValueError(f"A reference in {path} predates the PR. Resolve it manually.")

        def replace(match):
            # Allow a bare filename, a repository path or a relative Markdown link.
            # A URL or another directory with the same basename is ambiguous.
            line_start = data.rfind(b"\n", 0, match.start()) + 1
            prefix = re.split(rb"[\s`\[\]()<>'\"]", data[line_start:match.start()])[-1]
            if prefix.endswith(b"/"):
                linked = Path(os.fsdecode(prefix).lstrip("/")) / os.fsdecode(match[0])
                relative = Path(os.path.normpath(path.parent / linked))
                if linked not in moves and relative not in moves:
                    raise ValueError(f"Ambiguous link in {path}: {os.fsdecode(prefix + match[0])}")
            return names[match[0]]

        edits[path] = pattern.sub(replace, data)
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
