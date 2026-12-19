import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Broadcast each department total back to the people in that department.
    department_sum = paid.groupby("dept", dropna=False).salary.transform("sum")
    # Attach the departmental total to every paid employee without collapsing individual rows.
    answer = paid.assign(dept_total=department_sum).sort_values(["dept", "id"])
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "dept", "salary", "dept_total"]]
