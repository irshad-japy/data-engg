import pandas as pd


def solve(employees):
    # Keep employees in either listed department.
    answer = employees.query("dept in ['IT','HR']").sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "dept"]]
