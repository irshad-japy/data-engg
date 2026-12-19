import pandas as pd


def solve(sales):
    # Keep one row per customer per active day.
    days = (
        sales[["customer", "day"]].drop_duplicates().sort_values(["customer", "day"])
    )
    # Subtract the day position to obtain a shared key for consecutive days.
    days["island"] = pd.to_datetime(days.day) - pd.to_timedelta(
        days.groupby("customer").cumcount(), unit="D"
    )
    # Collapse repeated dates first. Within each streak the date minus its sequence number stays constant. Summarize each streak.
    answer = (
        days.groupby(["customer", "island"])
        .agg(start_day=("day", "min"), end_day=("day", "max"), days=("day", "size"))
        .reset_index()
        .sort_values(["customer", "start_day"])
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["customer", "start_day", "end_day", "days"]]
