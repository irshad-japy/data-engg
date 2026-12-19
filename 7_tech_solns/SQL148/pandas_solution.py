import pandas as pd


def solve(incoming):
    # Put unique versions of employee 1 in date order.
    history = incoming.query("id==1").drop_duplicates().sort_values("updated")
    # For ID 1 use the following update as the exclusive end of each version. The newest version stays open.
    answer = history.assign(
        valid_from=history.updated, valid_to=history.updated.shift(-1)
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["id", "name", "salary", "valid_from", "valid_to"]]
