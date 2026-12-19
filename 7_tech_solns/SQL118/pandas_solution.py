import pandas as pd


def solve(employees, departments):
    # Keep departments whose code never appears on an employee.
    answer = departments[~departments.dept.isin(employees.dept)].sort_values("dept")
    # Return the requested columns in the same order as the SQL result.
    return answer[["dept"]]
