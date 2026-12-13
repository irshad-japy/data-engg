import pandas as pd

# Sample DataFrame with duplicates
data = {'Date': ['2024-01-01', '2024-01-01', '2024-01-01', '2024-01-02'],
        'Category': ['A', 'A', 'B', 'A'],
        'Value': [10, 12, 20, 15]}
df = pd.DataFrame(data)
print("📥 Original DataFrame:")
print(df)

# Create a pivot table with aggregation (default is mean)
pivot_table_df = pd.pivot_table(df, values='Value', index='Date', columns='Category')
print("\nPivot Table (default aggfunc='mean'):")
print(pivot_table_df)

# Create a pivot table with a custom aggregation function (sum)
pivot_table_sum_df = pd.pivot_table(df, values='Value', index='Date', columns='Category', aggfunc='sum')
print("\nPivot Table (aggfunc='sum'):")
print(pivot_table_sum_df)

# Create a pivot table with multiple aggregation functions
pivot_table_multi_agg_df = pd.pivot_table(df, values='Value', index='Date', columns='Category', aggfunc=['sum', 'mean', 'count'])
print("\nPivot Table (multiple aggfuncs):")
print(pivot_table_multi_agg_df)