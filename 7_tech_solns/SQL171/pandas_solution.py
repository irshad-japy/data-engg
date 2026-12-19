import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Broadcast each department total back to the people in that department.
    department_sum = paid.groupby("dept", dropna=False).salary.transform("sum")
    # Divide each salary by its own department total. Guard a zero total and round the percentage.
    answer = paid.assign(
        pct=(100 * paid.salary / department_sum.replace(0, float("nan"))).round(2)
    ).sort_values(["dept", "id"])
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "dept", "pct"]]
