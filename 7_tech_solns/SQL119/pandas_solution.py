import pandas as pd


def solve(employees, departments):
    # Keep unmatched rows from both sides. Show only the department code from the lookup table.
    answer = (
        employees.merge(
            departments.rename(columns={"dept": "code"}),
            left_on="dept",
            right_on="code",
            how="outer",
        )
        .drop(columns="dept")
        .rename(columns={"code": "dept"})
        .sort_values(["name", "dept"], na_position="first")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer[["name", "dept"]]
