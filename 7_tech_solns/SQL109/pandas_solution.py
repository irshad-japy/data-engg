import pandas as pd


def solve(employees):
    # Give missing pay its own label before classifying known salaries.
    answer = employees.assign(
        band=employees.salary.map(
            lambda x: "Unknown" if pd.isna(x) else "High" if x >= 100 else "Standard"
        )
    ).sort_values("id")
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "band"]]
