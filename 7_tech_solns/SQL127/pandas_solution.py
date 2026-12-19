import pandas as pd


def solve(incoming, target):
    # Find incoming IDs absent from the target and remove duplicates.
    answer = (
        incoming[~incoming.id.isin(target.id)]
        .drop_duplicates("id")
        .sort_values("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["id"]]
