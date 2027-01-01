# Planning: one week number across every repo

Goal: anyone can see where the work is and where it is going, the same way in every repo.

## The rule
1. **Milestones say what a stage proves** (see `docs/ROADMAP.md`). They are about goals, not dates.
2. **Every issue and pull request carries one `wk:YYYY-WW` label** for the ISO week it is worked or planned in. ISO weeks run Monday to Sunday; week 1 holds the first Thursday; some years have a week 53 (2026 does, 28 Dec to 3 Jan).
3. **Work that spans weeks keeps every label it used.** The number of `wk:` labels is how long it ran. Add the new week's label when work continues; never remove the old ones.
4. **An epic is an issue labelled `epic` with sub-issues.** Its weeks are the union of its children's weeks.
5. **Nothing stays on last week's plan.** On Monday, open items from the week before get the new week's label, or are closed with a reason.

## Setup in a repo
```
python3 scripts/weeks.py ensure OWNER/REPO 6          # dry run: shows the labels it would create
python3 scripts/weeks.py ensure OWNER/REPO 6 --apply  # creates the next six weeks
```
`python3 scripts/weeks.py label 2027-01-04` prints `wk:2027-01`.

## Monday check (five minutes)
- Every open PR has a `wk:` label for this week or the weeks it has been open.
- Anything older than three weeks with no movement: say why, or close it with a comment that records the decision.
- Post the counts per week in the team room so nobody has to open GitHub to see the state.
