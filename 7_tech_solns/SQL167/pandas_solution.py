import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Divide the headcount by four and save the remainder.
    size, extra = divmod(len(paid), 4)
    # Split sorted people into four balanced groups. Give any extra rows to the earliest groups.
    answer = paid.assign(
        bucket=[
            group + 1 for group in range(4) for _ in range(size + int(group < extra))
        ]
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary", "bucket"]]
