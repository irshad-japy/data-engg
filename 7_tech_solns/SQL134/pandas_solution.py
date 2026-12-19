import pandas as pd


def solve(incoming):
    # Repeat the newest date beside every row with the same ID.
    newest = incoming.groupby("id").updated.transform("max")
    # Keep rows at that date and remove exact copies.
    latest = incoming[incoming.updated == newest][
        ["id", "name", "salary"]
    ].drop_duplicates()
    # Find the maximum update date within each ID. Keep distinct rows on that date.
    answer = latest.sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["id", "name", "salary"]]
