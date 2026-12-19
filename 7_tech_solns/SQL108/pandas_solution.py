import pandas as pd


def solve(employees):
    # Display zero for a missing salary while leaving the source unchanged.
    answer = employees.assign(salary_display=employees.salary.fillna(0)).sort_values(
        "id"
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "salary_display"]]
