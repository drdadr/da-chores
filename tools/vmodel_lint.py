#!/usr/bin/env python3
"""Sanity checks and ID allocation for the V-model .feature.md files.

See docs/README.md for the V-model layout and the traceability tag
convention (@id:<PREFIX>-<NNN> and @upstream:<ID>).
"""

import argparse
import json
import re
import sys
from pathlib import Path

STAGE_ORDER = ["REQ", "SYS", "ARC", "ADR"]
ROOT_STAGE = "REQ"
LOWEST_STAGE = "ADR"
EXTERNAL = "external"

ID_TAG_RE = re.compile(r"^@id:\s*(\S+)\s*$", re.MULTILINE)
UPSTREAM_TAG_RE = re.compile(r"^@upstream:\s*(\S+)\s*$", re.MULTILINE)
# Markdown with Gherkin (MDG) wraps tags in single backticks: `@id:REQ-001`
BACKTICK_TAG_RE = re.compile(r"`(@id:[^\s`]+|@upstream:[^\s`]+)`")
FEATURE_HEADER_RE = re.compile(r"^#\s+Feature\b", re.MULTILINE)
ID_FORMAT_RE = re.compile(r"^[A-Z]+-\d{3,}$")

STAGE_DIRS = {
    "REQ": ("docs/specs",),
    "SYS": ("docs/system-design",),
    "ARC": ("docs/architecture",),
    "ADR": ("lib",),  # module ADRs must live in an adr/ subdirectory under lib/
}


def default_root():
    return Path(__file__).resolve().parent.parent


def index_path(root):
    return root / "tools" / "vmodel-index.json"


def find_feature_files(root):
    return sorted(p for p in root.rglob("*.feature.md") if ".git" not in p.parts)


def parse_feature_file(path):
    text = path.read_text(encoding="utf-8")
    ids = ID_TAG_RE.findall(text)
    upstreams = UPSTREAM_TAG_RE.findall(text)
    for tag in BACKTICK_TAG_RE.findall(text):
        tag = tag.replace(" ", "")
        if tag.startswith("@id:"):
            ids.append(tag[len("@id:"):])
        elif tag.startswith("@upstream:"):
            upstreams.append(tag[len("@upstream:"):])
    return ids, upstreams, bool(FEATURE_HEADER_RE.search(text))


def load_items(root):
    items = []
    for path in find_feature_files(root):
        ids, upstreams, has_feature_header = parse_feature_file(path)
        items.append({
            "path": path,
            "ids": ids,
            "id": ids[0] if ids else None,
            "upstreams": upstreams,
            "has_feature_header": has_feature_header,
        })
    return items


def prefix_of(item_id):
    return item_id.split("-", 1)[0] if item_id else None


def run_checks(root):
    errors = []
    warnings = []
    items = load_items(root)
    known_ids = {it["id"] for it in items if it["id"]}

    seen = {}
    for it in items:
        rel = it["path"].relative_to(root)
        if not it["ids"]:
            errors.append(f"{rel}: missing @id tag")
            continue
        if not it["has_feature_header"]:
            errors.append(f"{rel}: missing `# Feature` header (Markdown with Gherkin format)")
        if len(it["ids"]) > 1:
            errors.append(f"{rel}: multiple @id tags: {', '.join(it['ids'])}")
        item_id = it["id"]
        if not ID_FORMAT_RE.match(item_id):
            errors.append(f"{rel}: @id {item_id!r} does not match PREFIX-NNN format")
        if item_id in seen:
            errors.append(f"{rel}: duplicate @id {item_id} (also used in {seen[item_id]})")
        else:
            seen[item_id] = rel

    for it in items:
        if not it["id"]:
            continue
        rel = it["path"].relative_to(root)
        prefix = prefix_of(it["id"])

        expected = STAGE_DIRS.get(prefix)
        if expected is not None:
            posix = rel.as_posix()
            if prefix == "ADR":
                ok = posix.startswith("lib/") and "/adr/" in posix
            else:
                ok = any(posix.startswith(d + "/") for d in expected)
            if not ok:
                warnings.append(
                    f"{rel}: {it['id']} prefix {prefix} does not match expected location {expected[0]}"
                )

        if prefix == ROOT_STAGE:
            if not it["upstreams"]:
                errors.append(f"{rel}: root spec is missing @upstream:external")
        else:
            if not it["upstreams"]:
                errors.append(f"{rel}: {it['id']} has no @upstream link")
            elif all(u == EXTERNAL for u in it["upstreams"]):
                errors.append(
                    f"{rel}: {it['id']} only links @upstream:external but is not a root spec"
                )

        for u in it["upstreams"]:
            if u != EXTERNAL and u not in known_ids:
                errors.append(
                    f"{rel}: {it['id']} has dangling @upstream:{u} (no feature file with that @id)"
                )

    for it in items:
        if not it["id"]:
            continue
        if prefix_of(it["id"]) == LOWEST_STAGE:
            continue
        rel = it["path"].relative_to(root)
        downstream = [o["id"] for o in items if o["id"] and it["id"] in o["upstreams"]]
        if not downstream:
            warnings.append(f"{rel}: {it['id']} has no downstream item linking to it")

    return errors, warnings


def load_index(root):
    path = index_path(root)
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"counters": {}, "used": [], "retired": []}


def save_index(root, index):
    path = index_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")


def resolve_root(args):
    return Path(args.root).resolve() if args.root else default_root()


def cmd_check(args):
    root = resolve_root(args)
    errors, warnings = run_checks(root)
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    if errors:
        print(f"FAIL: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    if warnings and args.strict:
        print(f"FAIL (--strict): {len(warnings)} warning(s) treated as errors")
        return 1
    print(f"OK: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 0


def cmd_next_id(args):
    prefix = args.prefix.upper()
    if prefix not in STAGE_ORDER:
        print(f"ERROR: unknown prefix {args.prefix!r}; expected one of: {', '.join(STAGE_ORDER)}")
        return 1
    root = resolve_root(args)
    index = load_index(root)
    used_in_files = {it["id"] for it in load_items(root) if it["id"]}
    taken = set(index["used"]) | set(index["retired"]) | used_in_files
    n = index["counters"].get(prefix, 0) + 1
    while f"{prefix}-{n:03d}" in taken:
        n += 1
    new_id = f"{prefix}-{n:03d}"
    index["counters"][prefix] = n
    index["used"].append(new_id)
    save_index(root, index)
    print(new_id)
    return 0


def cmd_retire(args):
    item_id = args.id.upper()
    if not ID_FORMAT_RE.match(item_id):
        print(f"ERROR: {args.id!r} does not match PREFIX-NNN format")
        return 1
    root = resolve_root(args)
    index = load_index(root)
    if item_id not in index["retired"]:
        index["retired"].append(item_id)
    save_index(root, index)
    print(f"retired {item_id}")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="vmodel_lint",
        description="V-model BDD sanity checks and ID allocation for .feature.md files",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser("check", help="run sanity checks over all .feature.md files")
    p_check.add_argument("--root", help="repository root (default: parent of tools/)")
    p_check.add_argument("--strict", action="store_true",
                         help="treat warnings as failures")
    p_check.set_defaults(func=cmd_check)

    p_next = sub.add_parser("next-id", help="allocate and print the newest unused ID for a prefix")
    p_next.add_argument("prefix", help=f"one of: {', '.join(STAGE_ORDER)}")
    p_next.add_argument("--root", help="repository root (default: parent of tools/)")
    p_next.set_defaults(func=cmd_next_id)

    p_retire = sub.add_parser("retire", help="mark an ID as retired so it is never reissued")
    p_retire.add_argument("id", help="ID to retire, e.g. REQ-002")
    p_retire.add_argument("--root", help="repository root (default: parent of tools/)")
    p_retire.set_defaults(func=cmd_retire)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
