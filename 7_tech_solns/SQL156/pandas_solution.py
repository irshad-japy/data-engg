import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Count pay levels independently inside each department. Retain ties at either of the top two levels.
    answer = (
        paid.assign(
            dr=paid.groupby("dept", dropna=False).salary.rank(
                method="dense", ascending=False
            )
        )
        .query("dr<=2")
        .sort_values(["dept", "dr", "name"])
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "dept", "salary", "dr"]]
