import pandas as pd


def solve(employees):
    # Compare the beginning of the name to A ignoring ASCII case.
    answer = employees[employees.name.str.upper().str.startswith("A")]
    # Return the requested columns in the same order as the SQL result.
    return answer[["name"]]
