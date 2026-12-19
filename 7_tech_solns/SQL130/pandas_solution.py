import pandas as pd


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.dropna(subset=["salary"]).sort_values(
        ["salary", "id"], ascending=[False, True]
    )
    # Remove the highest pay level. The largest remaining value is second, or null if none remains.
    answer = pd.DataFrame(
        [
            dict(
                second_salary=employees.loc[
                    employees.salary < employees.salary.max(), "salary"
                ].max()
            )
        ]
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["second_salary"]]
