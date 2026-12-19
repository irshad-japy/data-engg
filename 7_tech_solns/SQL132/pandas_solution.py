import pandas as pd


def solve(incoming):
    # Count records for each ID. Keep IDs that occur more than once even if the salaries differ.
    answer = incoming.groupby("id").size().reset_index(name="n").query("n>1")
    # Return the requested columns in the same order as the SQL result.
    return answer[["id", "n"]]
