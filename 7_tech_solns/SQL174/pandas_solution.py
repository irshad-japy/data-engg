import pandas as pd


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.sort_values(["customer", "day", "id"])
    # Measure elapsed days since this customer's previous purchase.
    gaps = pd.to_datetime(orders.day).groupby(orders.customer).diff().dt.days
    # Mark a new session with one. A gap of exactly two days stays in the same session.
    starts = (gaps.isna() | gaps.gt(2)).astype(int)
    # Start a session at the first order or after a gap greater than two days. Count starts separately per customer.
    answer = orders.assign(session_id=starts.groupby(orders.customer).cumsum())
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "id", "day", "session_id"]]
