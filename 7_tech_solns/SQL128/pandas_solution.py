import pandas as pd


def solve(employees):
    # Compare each known salary with the single company average.
    answer = employees[employees.salary > employees.salary.mean()].sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary"]]
