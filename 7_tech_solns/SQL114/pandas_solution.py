import pandas as pd


def solve(employees):
    # Count people per department first. Apply the threshold to the counts.
    answer = employees.groupby("dept").size().reset_index(name="n").query("n>=3")
    # Return the requested columns in the same order as the SQL result.
    return answer[["dept", "n"]]
