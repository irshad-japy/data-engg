import pandas as pd


def solve(sales):
    # Combine every sale into one revenue figure.
    answer = pd.DataFrame([dict(revenue=sales.amount.sum(min_count=1))])
    # Return the requested columns in the same order as the SQL result.
    return answer[["revenue"]]
