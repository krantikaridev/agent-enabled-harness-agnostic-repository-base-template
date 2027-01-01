#!/usr/bin/env python3
"""ISO week helper for the planning rule in docs/PLANNING.md.

  weeks.py label [YYYY-MM-DD]      print wk:YYYY-WW for that date (default: today)
  weeks.py range N [YYYY-MM-DD]    print the labels for this week and the next N-1
  weeks.py ensure REPO N           create missing wk: labels for N weeks with gh (dry run unless --apply)
Weeks are ISO: Monday to Sunday, week 1 holds the first Thursday. Week 53 exists in some years.
"""
import datetime as dt
import subprocess
import sys

COLOR, DESC = "5319e7", "Week {} (ISO) worked or planned"


def label(day: dt.date) -> str:
    y, w, _ = day.isocalendar()
    return f"wk:{y}-{w:02d}"


def labels(day: dt.date, n: int) -> list[str]:
    return [label(day + dt.timedelta(weeks=i)) for i in range(n)]


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] not in ("label", "range", "ensure"):
        print(__doc__)
        return 2
    cmd, apply = argv[1], "--apply" in argv
    args = [a for a in argv[2:] if a != "--apply"]
    if cmd == "label":
        print(label(dt.date.fromisoformat(args[0]) if args else dt.date.today()))
    elif cmd == "range":
        day = dt.date.fromisoformat(args[1]) if len(args) > 1 else dt.date.today()
        print("\n".join(labels(day, int(args[0]))))
    else:
        repo, n = args[0], int(args[1])
        have = set(subprocess.run(["gh", "label", "list", "--repo", repo, "--limit", "500", "--json", "name", "--jq", ".[].name"],
                                  capture_output=True, text=True, check=True).stdout.split())
        for name in labels(dt.date.today(), n):
            if name in have:
                print(f"have    {name}")
            elif apply:
                subprocess.run(["gh", "label", "create", name, "--repo", repo, "--color", COLOR,
                                "--description", DESC.format(name[3:])], check=True)
                print(f"created {name}")
            else:
                print(f"would create {name}  (add --apply)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
