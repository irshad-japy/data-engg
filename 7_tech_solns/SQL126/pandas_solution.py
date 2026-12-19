import pandas as pd


def solve(incoming, target):
    # Keep each shared ID once.
    answer = (
        incoming[incoming.id.isin(target.id)].drop_duplicates("id").sort_values("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["id"]]
