import pandas as pd

# Create a sample DataFrame (wide format)
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Course_Math': [90, 85, 92],
    'Course_Science': [78, 88, 80],
    'Course_History': [95, 70, 85]
}
df = pd.DataFrame(data)

print("Original DataFrame (Wide Format):")
print(df)

# Unpivot the DataFrame using pd.melt()
# 'id_vars' specifies columns to keep as identifier variables
# 'value_vars' specifies columns to unpivot
# 'var_name' and 'value_name' are for renaming the new columns
df_unpivoted = pd.melt(df, 
                       id_vars=['Name'], 
                       value_vars=['Course_Math', 'Course_Science', 'Course_History'],
                       var_name='Subject', 
                       value_name='Score')

print("\nUnpivoted DataFrame (Long Format):")
print(df_unpivoted)