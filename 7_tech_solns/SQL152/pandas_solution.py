import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Restart numbering for every department. Keep its first person after sorting by pay and ID.
    answer = (
        paid.assign(rn=paid.groupby("dept", dropna=False).cumcount() + 1)
        .query("rn==1")
        .sort_values("dept")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "dept", "salary", "rn"]]
