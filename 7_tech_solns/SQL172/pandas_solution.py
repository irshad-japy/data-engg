import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Start with the lowest pay and order ties by ID.
    ascending = paid.sort_values(["salary", "id"])
    # Add salaries in ascending order. ROWS advances one person at a time while RANGE includes everyone tied at this salary.
    answer = ascending.assign(
        row_total=ascending.salary.cumsum(),
        range_total=ascending.salary.map(
            ascending.groupby("salary").salary.sum().cumsum()
        ),
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary", "row_total", "range_total"]]
