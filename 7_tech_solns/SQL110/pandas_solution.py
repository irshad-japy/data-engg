import pandas as pd


def solve(employees):
    # Count every person, then count only populated salary values.
    answer = pd.DataFrame(
        [dict(staff=len(employees), known=employees.salary.count())]
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["staff", "known"]]
