#!/usr/bin/env python3
"""Validate roadmap Task IDs/status/dependencies; print evidence-free progress counts.
Run from any directory: python3 scripts/progress.py
Optional --markdown produces a report table. Does not mutate project files.
"""
from pathlib import Path
from collections import Counter, defaultdict
import argparse
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
STATUSES = ("TODO", "IN_PROGRESS", "BLOCKED", "DONE")
TASK_ID = re.compile(r"^\d{2}-\d{3}$")

def load_roadmap():
    tasks = {}
    errors = []
    phase = None
    for lineno, line in enumerate((ROOT / "planning" / "ROADMAP.md").read_text(encoding="utf-8").splitlines(), 1):
        entry = re.match(r"^## Phase (\d{2})\b", line)
        if entry:
            phase = entry.group(1)
        if not line.startswith("|"):
            continue
        fields = [part.strip() for part in line.strip().strip("|").split("|")]
        if not fields or not TASK_ID.fullmatch(fields[0]):
            continue
        if len(fields) != 6:
            errors.append(f"Line {lineno}: task must have six columns")
            continue
        task, name, scope, deps, status, acceptance = fields
        if task in tasks:
            errors.append(f"Duplicate task {task}")
            continue
        if phase != task[:2]:
            errors.append(f"{task}: wrong phase heading")
        if status not in STATUSES:
            errors.append(f"{task}: invalid status {status!r}")
        if not name or not scope or not acceptance:
            errors.append(f"{task}: missing required field")
        tasks[task] = dict(name=name, scope=scope, deps=deps, status=status)
    if not tasks:
        errors.append("No task rows found")
    for task, data in tasks.items():
        for dep in data["deps"].split(";"):
            dep = dep.strip()
            if dep in ("—", "-"):
                continue
            if dep not in tasks:
                errors.append(f"{task}: unknown dependency {dep}")
            if dep == task:
                errors.append(f"{task}: self-dependency")
    return tasks, errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--markdown", action="store_true", help="Print Markdown summary")
    args = parser.parse_args()
    tasks, errors = load_roadmap()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    by_phase = defaultdict(Counter)
    for task, row in tasks.items():
        by_phase[task[:2]][row["status"]] += 1
    counts = Counter(row["status"] for row in tasks.values())
    done, total = counts["DONE"], len(tasks)
    print(f"YMo User: {done}/{total} DONE ({100 * done / total:.1f}% task count, not effort/time)")
    if args.markdown:
        print("| Phase | Total | DONE | IN_PROGRESS | BLOCKED | TODO |")
        print("|---|---:|---:|---:|---:|---:|")
    for phase, c in sorted(by_phase.items()):
        cols = [phase, sum(c.values()), c["DONE"], c["IN_PROGRESS"], c["BLOCKED"], c["TODO"]]
        if args.markdown:
            print("| " + " | ".join(map(str, cols)) + " |")
        else:
            print(f"Phase {phase}: {c['DONE']}/{sum(c.values())} DONE, {c['IN_PROGRESS']} IN_PROGRESS, {c['BLOCKED']} BLOCKED, {c['TODO']} TODO")
    active = [(task, x) for task, x in tasks.items() if x["status"] in ("IN_PROGRESS", "BLOCKED")]
    print("\nActive / blocked:")
    for task, x in active:
        print(f"- {task} [{x['status']}] {x['name']}")
    if not active:
        print("- None marked")
    print("\nNext unblocked TODO tasks (all listed dependencies DONE):")
    ready = []
    for task, row in tasks.items():
        deps = [dep.strip() for dep in row["deps"].split(";") if dep.strip() not in ("—", "-")]
        if row["status"] == "TODO" and all(tasks[dep]["status"] == "DONE" for dep in deps):
            ready.append((task, row))
    for task, row in ready:
        print(f"- {task}: {row['name']}")
    if not ready:
        print("- None")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
