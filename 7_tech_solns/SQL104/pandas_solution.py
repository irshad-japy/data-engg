import pandas as pd


def solve(employees):
    # Include both ends of the 60 to 80 interval.
    answer = employees.query("60 <= salary <= 80").sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary"]]
