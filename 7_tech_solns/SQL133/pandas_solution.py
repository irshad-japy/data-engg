import pandas as pd


def solve(incoming):
    # Compare all four fields so two versions of Ana survive while identical Ben rows collapse.
    answer = incoming.drop_duplicates().sort_values(["id", "updated"])
    # Return the requested columns in the same order as the SQL result.
    return answer[["id", "name", "salary", "updated"]]
