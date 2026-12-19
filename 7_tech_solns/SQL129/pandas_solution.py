import pandas as pd


def solve(employees):
    # Attach the departmental average to every employee before filtering. Exclude missing department codes.
    answer = employees[
        employees.salary > employees.groupby("dept").salary.transform("mean")
    ].sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary"]]
