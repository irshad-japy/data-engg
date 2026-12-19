import pandas as pd


def solve(employees):
    # Drop unknown departments before taking one copy of each code.
    answer = (
        employees.dropna(subset=["dept"]).drop_duplicates("dept").sort_values("dept")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["dept"]]
