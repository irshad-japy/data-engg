import pandas as pd


def solve(employees, departments):
    # Match department codes and exclude employees with no matching row.
    answer = employees.merge(departments, on="dept").sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "label"]]
