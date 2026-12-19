import pandas as pd


def solve(incoming, target):
    # Stack both lists and remove repeated IDs.
    answer = pd.concat([incoming, target]).drop_duplicates("id").sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["id"]]
