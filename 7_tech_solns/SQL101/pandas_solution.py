import pandas as pd


def solve(employees):
    # Keep salaries at or above 80, including both employees on the boundary.
    answer = employees.query("salary >= 80").sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary"]]
