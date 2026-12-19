import pandas as pd


def solve(employees, incoming):
    # Count missing salaries and repeated keys separately. Each repeated key contributes one failure.
    answer = pd.DataFrame(
        {
            "check_name": ["missing_salary", "duplicate_keys"],
            "failures": [
                employees.salary.isna().sum(),
                incoming.groupby("id").size().gt(1).sum(),
            ],
        }
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["check_name", "failures"]]
