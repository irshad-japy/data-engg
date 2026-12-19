import pandas as pd


def solve(incoming, target):
    # Repeat the newest date beside every row with the same ID.
    newest = incoming.groupby("id").updated.transform("max")
    # Keep rows at that date and remove exact copies.
    latest = incoming[incoming.updated == newest][
        ["id", "name", "salary"]
    ].drop_duplicates()
    # Combine latest incoming versions with untouched target IDs. Preview the merged state without writing to the target.
    answer = pd.concat([latest, target[~target.id.isin(latest.id)]]).sort_values(
        "id"
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["id", "name", "salary"]]
