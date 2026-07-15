"""
Data structures — sorting, filtering, and grouping records.

A practical, end-to-end example: take a list of dictionaries (a common shape
for real data) and slice it every which way. These are the moves you'll use
when wrangling rows from a CSV, an API, or a database.

Run me:
    python3 examples/data_structures/sorting_and_grouping.py

Further reading:
    - Sorting HOWTO (key, reverse): https://docs.python.org/3/howto/sorting.html
    - itertools.groupby:            https://docs.python.org/3/library/itertools.html#itertools.groupby
    - defaultdict:                  https://docs.python.org/3/library/collections.html#collections.defaultdict
    - operator.itemgetter:          https://docs.python.org/3/library/operator.html#operator.itemgetter
"""

from collections import defaultdict
from itertools import groupby


PEOPLE = [
    {"name": "Ada", "team": "platform", "salary": 95_000},
    {"name": "Grace", "team": "platform", "salary": 110_000},
    {"name": "Linus", "team": "kernel", "salary": 105_000},
    {"name": "Guido", "team": "language", "salary": 120_000},
    {"name": "Alan", "team": "kernel", "salary": 98_000},
]


def main() -> None:
    # --- Sorting by a field -----------------------------------------------
    by_salary = sorted(PEOPLE, key=lambda p: p["salary"], reverse=True)
    print("=== highest paid first ===")
    for p in by_salary:
        print(f"  {p['name']:<6} {p['salary']:>7,}")

    # --- Sorting by multiple fields ---------------------------------------
    # Sort by team (A->Z), then by salary (high->low) within each team.
    by_team_then_pay = sorted(PEOPLE, key=lambda p: (p["team"], -p["salary"]))
    print("=== team, then pay ===")
    for p in by_team_then_pay:
        print(f"  {p['team']:<9} {p['name']:<6} {p['salary']:>7,}")

    # --- Filtering --------------------------------------------------------
    well_paid = [p["name"] for p in PEOPLE if p["salary"] >= 100_000]
    print(f"=== earning >= 100k: {well_paid}")

    # --- Grouping with defaultdict (works on unsorted data) ---------------
    teams = defaultdict(list)
    for p in PEOPLE:
        teams[p["team"]].append(p["name"])
    print("=== members by team ===")
    for team, members in sorted(teams.items()):
        print(f"  {team}: {members}")

    # --- Aggregating per group --------------------------------------------
    print("=== average salary by team ===")
    totals = defaultdict(lambda: [0, 0])   # team -> [sum, count]
    for p in PEOPLE:
        totals[p["team"]][0] += p["salary"]
        totals[p["team"]][1] += 1
    for team, (total, count) in sorted(totals.items()):
        print(f"  {team:<9} {total / count:>9,.0f}")

    # --- itertools.groupby: consecutive runs (requires sorted input) ------
    # groupby only groups ADJACENT equal keys, so sort by the key first.
    print("=== groupby (sorted by team) ===")
    ordered = sorted(PEOPLE, key=lambda p: p["team"])
    for team, group in groupby(ordered, key=lambda p: p["team"]):
        names = [p["name"] for p in group]
        print(f"  {team}: {names}")


if __name__ == "__main__":
    main()
