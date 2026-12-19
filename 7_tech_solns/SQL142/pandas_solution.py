import pandas as pd


def solve(employees):
    # Count only staff assigned to Finance.
    count = employees.dept.eq("FIN").sum()
    # Count FIN employees. Return null when the divisor is zero.
    answer = pd.DataFrame([dict(metric=100 / count if count else None)])
    # Return the requested columns in the same order as the SQL result.
    return answer[["metric"]]
