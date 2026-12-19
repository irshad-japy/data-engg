import pandas as pd


def solve(incoming, target):
    # Stack IDs while keeping every repeated occurrence.
    answer = pd.concat([incoming, target]).sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["id"]]
