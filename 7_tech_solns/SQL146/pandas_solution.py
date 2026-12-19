import pandas as pd


def solve(incoming, target):
    # Repeat the newest date beside every row with the same ID.
    newest = incoming.groupby("id").updated.transform("max")
    # Keep rows at that date and remove exact copies.
    latest = incoming[incoming.updated == newest][
        ["id", "name", "salary"]
    ].drop_duplicates()
    # Join latest pay to existing IDs. Keep only known salaries that changed, excluding new IDs.
    answer = (
        latest.merge(target, on="id", suffixes=("_new", "_old"))
        .dropna(subset=["salary_old", "salary_new"])
        .query("salary_new!=salary_old")
        .rename(columns={"salary_old": "old_salary", "salary_new": "new_salary"})
        .sort_values("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["id", "old_salary", "new_salary"]]
