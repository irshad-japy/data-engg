import pandas as pd


def solve(employees):
    # Use a second copy of employees as a manager directory. Preserve top-level managers.
    answer = employees.merge(
        employees[["id", "name"]].rename(
            columns={"id": "manager_id", "name": "manager"}
        ),
        how="left",
        on="manager_id",
    ).sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "manager"]]
