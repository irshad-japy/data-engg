import pandas as pd


def solve(employees, departments):
    # Start with every employee. Leave the label blank when no department matches.
    answer = employees.merge(departments, on="dept", how="left").sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "label"]]
