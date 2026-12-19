import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Count distinct pay levels. Skip the first two and take one value. Both 80s consume just one position.
    answer = paid.drop_duplicates("salary").iloc[2:3]
    # Return the requested columns in the same order as the SQL result.
    return answer[["salary"]]
