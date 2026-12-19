import pandas as pd


def solve(incoming):
    # Remove identical copies and select the newest version per ID. Add a stable event key if different updates share a timestamp.
    answer = (
        incoming.drop_duplicates()
        .sort_values(["id", "updated"], ascending=[True, False])
        .drop_duplicates("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["id", "name", "salary", "updated"]]
