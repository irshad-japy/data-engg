import pandas as pd


def solve(employees):
    # Find the smallest and largest known salaries in one pass.
    answer = pd.DataFrame(
        [dict(low=employees.salary.min(), high=employees.salary.max())]
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["low", "high"]]
