import pandas as pd


def solve(sales):
    # Produce one revenue total per customer.
    totals = sales.groupby("customer", as_index=False).agg(total=("amount", "sum"))
    # Compare raw revenue with the sum of customer totals. A nonzero difference signals a mismatch.
    answer = pd.DataFrame(
        [
            dict(
                source_total=sales.amount.sum(),
                grouped_total=totals.total.sum(),
                difference=sales.amount.sum() - totals.total.sum(),
            )
        ]
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["source_total", "grouped_total", "difference"]]
