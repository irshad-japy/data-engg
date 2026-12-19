import pandas as pd


def solve(employees):
    # Trim spaces around each name and convert the letters to capitals.
    answer = employees.assign(
        normalized=employees.name.str.strip().str.upper()
    ).sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["id", "normalized"]]
