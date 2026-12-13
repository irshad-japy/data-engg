import pandas as pd

# Create a sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40]
}

df = pd.DataFrame(data)

print("📥 Original DataFrame:")
print(df)

# Shift 'Age' column down by 1 row
df['PrevAge'] = df['Age'].shift(1)

# Shift 'Age' column up by 1 row
df['NextAge'] = df['Age'].shift(-1)

print("\n📤 DataFrame After Applying shift():")
print(df)
