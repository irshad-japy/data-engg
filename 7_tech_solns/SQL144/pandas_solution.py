import pandas as pd


def solve(incoming):
    # Exclude the old watermark and include the new endpoint so adjacent batches do not overlap.
    answer = (
        incoming.query("'2026-01-01' < updated <= '2026-01-03'")
        .drop_duplicates()
        .sort_values("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["id", "name", "salary", "updated"]]
