#!/usr/bin/env python3
"""tankctl: small, dependency-free helper for Aquascape Diary state files.

Commands
  status   <tank.json> [--today YYYY-MM-DD] [--json]
           Overdue / due-soon milestones, routine tasks due, recent readings.
  plan     <template> --start YYYY-MM-DD [--templates FILE]
           Print milestone objects (JSON) for a template, with due dates.
  validate <tank.json>
           Check required fields, ids, dates and statuses.

Only the Python standard library is used, so it runs anywhere python3 does.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_TEMPLATES = HERE / "milestone_templates.json"
MILESTONE_STATUSES = {"pending", "done", "failed", "skipped"}
LIVESTOCK_STATUSES = {"active", "lost", "rehomed", "planned"}
DUE_SOON_DAYS = 3


def parse_date(value: str) -> date:
    return date.fromisoformat(value)


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def iter_milestones(tank: dict):
    """Yield (owner_label, milestone) for tank-level and per-item milestones."""
    for m in tank.get("milestones", []):
        yield "Tank", m
    for group in ("livestock", "plants"):
        for item in tank.get(group, []):
            if item.get("status", "active") not in ("active", "planned"):
                continue
            label = item.get("name") or item.get("id", "?")
            for m in item.get("milestones", []):
                yield label, m


def routine_due(tank: dict, today: date):
    out = []
    for r in tank.get("routine", []):
        every = r.get("every_days")
        last = r.get("last_done")
        if not every:
            continue
        if not last:
            out.append({"task": r["task"], "due": None, "days_late": None})
            continue
        due = parse_date(last) + timedelta(days=int(every))
        if due <= today + timedelta(days=1):
            out.append({"task": r["task"], "due": due.isoformat(), "days_late": (today - due).days})
    return out


def build_status(tank: dict, today: date) -> dict:
    overdue, due_soon, upcoming, done, failed = [], [], [], [], []
    for owner, m in iter_milestones(tank):
        status = m.get("status", "pending")
        entry = {"owner": owner, "label": m.get("label", m.get("key")), "due": m.get("due"),
                 "criteria": m.get("criteria", "")}
        if status == "done":
            done.append({**entry, "done_on": m.get("done_on")})
            continue
        if status == "failed":
            failed.append(entry)
            continue
        if status != "pending" or not m.get("due"):
            continue
        due = parse_date(m["due"])
        if due < today:
            overdue.append({**entry, "days_late": (today - due).days})
        elif due <= today + timedelta(days=DUE_SOON_DAYS):
            due_soon.append({**entry, "in_days": (due - today).days})
        else:
            upcoming.append({**entry, "in_days": (due - today).days})
    upcoming.sort(key=lambda e: e["in_days"])
    readings = sorted(tank.get("parameters", []), key=lambda p: p.get("date", ""))[-3:]
    setup = tank.get("setup_date")
    return {
        "tank": tank.get("name", tank.get("id")),
        "today": today.isoformat(),
        "tank_age_days": (today - parse_date(setup)).days if setup else None,
        "overdue": overdue,
        "due_soon": due_soon,
        "upcoming": upcoming[:5],
        "routine_due": routine_due(tank, today),
        "achievements": {"done": len(done), "failed": len(failed), "recent": done[-3:]},
        "recent_readings": readings,
    }


def print_status(s: dict) -> None:
    age = f" (day {s['tank_age_days']})" if s["tank_age_days"] is not None else ""
    print(f"# {s['tank']} - {s['today']}{age}\n")

    def section(title, rows, fmt):
        print(f"## {title}")
        print("\n".join(f"- {fmt(r)}" for r in rows) if rows else "- none")
        print()

    section("Overdue checks", s["overdue"],
            lambda r: f"{r['owner']}: {r['label']} (due {r['due']}, {r['days_late']}d late) - {r['criteria']}")
    section(f"Due in the next {DUE_SOON_DAYS} days", s["due_soon"],
            lambda r: f"{r['owner']}: {r['label']} (in {r['in_days']}d) - {r['criteria']}")
    section("Coming up", s["upcoming"],
            lambda r: f"{r['owner']}: {r['label']} ({r['due']})")
    section("Routine tasks due", s["routine_due"],
            lambda r: f"{r['task']}" + (f" (due {r['due']})" if r["due"] else " (never logged)"))
    a = s["achievements"]
    print(f"## Achievements\n- {a['done']} milestones passed, {a['failed']} failed")
    for r in a["recent"]:
        print(f"  - {r['owner']}: {r['label']} ({r.get('done_on') or 'done'})")
    print()
    if s["recent_readings"]:
        print("## Latest readings")
        for p in s["recent_readings"]:
            vals = ", ".join(f"{k}={v}" for k, v in p.items() if k not in ("date", "source", "note"))
            print(f"- {p.get('date')}: {vals}")


def cmd_status(args) -> int:
    tank = load_json(Path(args.tank))
    today = parse_date(args.today) if args.today else date.today()
    s = build_status(tank, today)
    if args.json:
        json.dump(s, sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        print_status(s)
    return 0


def cmd_plan(args) -> int:
    templates = load_json(Path(args.templates))
    if args.template not in templates or args.template.startswith("_"):
        names = ", ".join(k for k in templates if not k.startswith("_"))
        print(f"Unknown template '{args.template}'. Available: {names}", file=sys.stderr)
        return 2
    start = parse_date(args.start)
    out = [{"key": t["key"], "label": t["label"], "criteria": t["criteria"],
            "due": (start + timedelta(days=t["day"])).isoformat(),
            "status": "pending", "done_on": None}
           for t in templates[args.template]]
    json.dump(out, sys.stdout, ensure_ascii=False, indent=2)
    print()
    return 0


def validate(tank: dict) -> list[str]:
    errors: list[str] = []
    for field in ("schema_version", "id", "name"):
        if field not in tank:
            errors.append(f"missing top-level field '{field}'")

    def check_date(where, value):
        if value is None:
            return
        try:
            parse_date(value)
        except (TypeError, ValueError):
            errors.append(f"{where}: bad date '{value}' (use YYYY-MM-DD)")

    check_date("setup_date", tank.get("setup_date"))
    seen = set()
    for group in ("livestock", "plants", "equipment"):
        for i, item in enumerate(tank.get(group, [])):
            where = f"{group}[{i}]"
            iid = item.get("id")
            if not iid:
                errors.append(f"{where}: missing id")
            elif iid in seen:
                errors.append(f"{where}: duplicate id '{iid}'")
            seen.add(iid)
            check_date(f"{where}.added", item.get("added"))
            if group == "livestock":
                if item.get("status", "active") not in LIVESTOCK_STATUSES:
                    errors.append(f"{where}: status must be one of {sorted(LIVESTOCK_STATUSES)}")
                if not isinstance(item.get("count", 1), int):
                    errors.append(f"{where}: count must be an integer")
    for owner, m in iter_milestones(tank):
        where = f"milestone '{m.get('key')}' ({owner})"
        if m.get("status", "pending") not in MILESTONE_STATUSES:
            errors.append(f"{where}: status must be one of {sorted(MILESTONE_STATUSES)}")
        check_date(f"{where}.due", m.get("due"))
        check_date(f"{where}.done_on", m.get("done_on"))
    for i, p in enumerate(tank.get("parameters", [])):
        check_date(f"parameters[{i}].date", p.get("date"))
    return errors


def cmd_validate(args) -> int:
    try:
        tank = load_json(Path(args.tank))
    except json.JSONDecodeError as exc:
        print(f"Invalid JSON: {exc}")
        return 1
    errors = validate(tank)
    if errors:
        print("\n".join(f"ERROR {e}" for e in errors))
        return 1
    print("OK")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="tankctl", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("status")
    s.add_argument("tank")
    s.add_argument("--today")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_status)
    pl = sub.add_parser("plan")
    pl.add_argument("template")
    pl.add_argument("--start", required=True)
    pl.add_argument("--templates", default=str(DEFAULT_TEMPLATES))
    pl.set_defaults(fn=cmd_plan)
    v = sub.add_parser("validate")
    v.add_argument("tank")
    v.set_defaults(fn=cmd_validate)
    args = p.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
