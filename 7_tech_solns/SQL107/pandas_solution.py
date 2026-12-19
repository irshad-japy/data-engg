import pandas as pd


def solve(employees):
    # Look for missing codes. An empty string would be a different value.
    answer = employees[employees.dept.isna()]
    # Return the requested columns in the same order as the SQL result.
    return answer[["name"]]
