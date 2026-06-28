
Open In Colab

# Import pandas library
import pandas as pd

# Create a Series
a = pd.Series()

# Create a DataFrame
pd.DataFrame()

# Read data from a CSV file
pd.read_csv()

# Read data from an Excel file
pd.read_excel()

# Read data from a JSON file
pd.read_json()

# Display the first 5 rows
df.head()

# Display the last 5 rows
df.tail()

# Show DataFrame information (columns, types, null values)
df.info()

# Generate statistical summary
# first tell them about quartiles (q1, q2, q3) and interquartile range (IQR)
df.describe()

# Return DataFrame dimensions (rows, columns)
df.shape

# Display column names
df.columns

# Display row index labels
df.index

# Select a column
df["column_name"]

# Select rows/columns by label
df.loc[]

# Select rows/columns by integer position
df.iloc[]

# Filter rows based on a condition
df[df["Age"] > 25]

# Add or update a column
df["new_column"] = values

# Rename columns
df.rename()

# Remove rows or columns
df.drop()

# Remove missing values
df.dropna()

# Sort values by column
df.sort_values()

# sort index
df.sort_index()

# Check for missing values
df.isnull()

# Check for non-missing values
df.notnull()

# Replace missing values
df.fillna()

# Find unique values
df.unique() # For a Series only

# Count unique values
df.nunique()

# Aggregate multiple statistics
df.agg()

# Group data and aggregate
df.groupby()

# Apply a function to values
df.apply()

# Join DataFrames using index
df.join()     # join works on index by default

# Merge DataFrames (SQL-style join)
pd.merge()    ### Highly recommended to learn the parameters of merge function (like on, how, left_on, right_on, etc.)

# Concatenate DataFrames
pd.concat()

# Create a pivot table
df.pivot_table()

# Reshape data from wide to long
pd.melt()

# Convert column to datetime
pd.to_datetime()

# Extract year from datetime
df["date"].dt.year

# Extract month from datetime
df["date"].dt.month

# Extract day from datetime
df["date"].dt.day

# Calculate sum
df.sum()

# Calculate mean
df.mean()

# Calculate median
df.median()

# Find minimum value
df.min()

# Find maximum value
df.max()

# Count non-null values
df.count()

# Calculate standard deviation
df.std()

# Calculate variance
df.var()

# Calculate correlation
df.corr()

# Get cumulative sum
df.cumsum()

# Get cumulative maximum
df.cummax()

# Get cumulative minimum
df.cummin()

# Remove duplicate rows
df.drop_duplicates()

# Check duplicated rows
df.duplicated()

# Sample random rows
df.sample()

# Transpose rows and columns
df.T

# Convert DataFrame to NumPy array
df.to_numpy()

# Convert DataFrame to dictionary
df.to_dict()

# Save DataFrame to CSV
df.to_csv()

# Save DataFrame to Excel
df.to_excel()

# Save DataFrame to JSON
df.to_json()
     

import pandas as pd
import numpy as np

# ============================================
# CREATE SERIES
# ============================================

print("===== SERIES =====")
s = pd.Series([10, 20, 30, 40])
print(s)

# ============================================
# CREATE DATAFRAME
# ============================================

print("\n===== DATAFRAME =====")

df = pd.DataFrame({
    "Name": ["Kiran", "Rahul", "Aman", "Priya", "Kiran"],
    "Age": [20, 25, 30, np.nan, 20],
    "Salary": [25000, 30000, 45000, 50000, 25000],
    "Department": ["IT", "HR", "IT", "Finance", "IT"],
    "Date": ["2024-01-10", "2024-02-15", "2024-03-20",
             "2024-04-25", "2024-01-10"]
})

print(df)

# ============================================
# HEAD & TAIL
# ============================================

print("\n===== HEAD =====")
print(df.head())

print("\n===== TAIL =====")
print(df.tail())

# ============================================
# INFO
# ============================================

print("\n===== INFO =====")
df.info()

# ============================================
# DESCRIBE
# ============================================

print("\n===== DESCRIBE =====")
print(df.describe())

# ============================================
# SHAPE, COLUMNS, INDEX
# ============================================

print("\nShape:", df.shape)
print("\nColumns:", df.columns)
print("\nIndex:", df.index)

# ============================================
# COLUMN SELECTION
# ============================================

print("\n===== SELECT COLUMN =====")
print(df["Name"])

# ============================================
# LOC
# ============================================

print("\n===== LOC =====")
print(df.loc[0])

print("\nName and Salary Columns:")
print(df.loc[:, ["Name", "Salary"]])

# ============================================
# ILOC
# ============================================

print("\n===== ILOC =====")
print(df.iloc[0])

print("\nFirst 3 Rows & First 2 Columns:")
print(df.iloc[0:3, 0:2])

# ============================================
# FILTERING
# ============================================

print("\n===== FILTER AGE > 25 =====")
print(df[df["Age"] > 25])

# ============================================
# ADD NEW COLUMN
# ============================================

df["Bonus"] = df["Salary"] * 0.10

print("\n===== BONUS COLUMN ADDED =====")
print(df)

# ============================================
# RENAME COLUMN
# ============================================

df.rename(columns={"Salary": "Income"}, inplace=True)

print("\n===== COLUMN RENAMED =====")
print(df)

# ============================================
# DROP COLUMN
# ============================================

df.drop("Bonus", axis=1, inplace=True)

print("\n===== BONUS DROPPED =====")
print(df)

# ============================================
# DROP NA
# ============================================

print("\n===== DROP NA =====")
print(df.dropna())

# ============================================
# SORT VALUES
# ============================================

print("\n===== SORT BY INCOME =====")
print(df.sort_values(by="Income"))

# ============================================
# SORT INDEX
# ============================================

print("\n===== SORT INDEX =====")
print(df.sort_index())

# ============================================
# ISNULL / NOTNULL
# ============================================

print("\n===== ISNULL =====")
print(df.isnull())

print("\n===== NOTNULL =====")
print(df.notnull())

# ============================================
# FILLNA
# ============================================

df["Age"] = df["Age"].fillna(df["Age"].mean())

print("\n===== FILLNA =====")
print(df)

# ============================================
# UNIQUE
# ============================================

print("\n===== UNIQUE DEPARTMENTS =====")
print(df["Department"].unique())

# ============================================
# NUNIQUE
# ============================================

print("\n===== NUNIQUE =====")
print(df.nunique())

# ============================================
# AGGREGATE
# ============================================

print("\n===== AGG =====")
print(
    df.agg({
        "Age": ["min", "max", "mean"],
        "Income": ["sum", "mean"]
    })
)

# ============================================
# GROUPBY
# ============================================

print("\n===== GROUPBY =====")
print(df.groupby("Department")["Income"].mean())

# ============================================
# APPLY
# ============================================

print("\n===== APPLY =====")

df["Income"] = df["Income"].apply(lambda x: x + 1000)

print(df)

# ============================================
# JOIN  left right inner outer
# ============================================

print("\n===== JOIN =====")

df1 = pd.DataFrame({
    "A": [1, 2, 3]
}, index=[0, 1, 2])

df2 = pd.DataFrame({
    "B": [4, 5, 6]
}, index=[0, 1, 2])

print(df1.join(df2))

# ============================================
# MERGE
# ============================================

print("\n===== MERGE =====")

emp = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["A", "B", "C"]
})

salary = pd.DataFrame({
    "ID": [1, 2, 3],
    "Salary": [20000, 30000, 40000]
})

print(pd.merge(emp, salary, on="ID"))

# ============================================
# CONCAT
# ============================================

print("\n===== CONCAT =====")
print(pd.concat([emp, emp]))

# ============================================
# PIVOT TABLE
# ============================================

print("\n===== PIVOT TABLE =====")
print(
    df.pivot_table(
        values="Income",
        index="Department",
        aggfunc="mean"
    )
)

# ============================================
# MELT
# ============================================

print("\n===== MELT =====")
print(pd.melt(emp, id_vars=["ID"]))

# ============================================
# DATETIME
# ============================================

df["Date"] = pd.to_datetime(df["Date"])

print("\n===== YEAR =====")
print(df["Date"].dt.year)

print("\n===== MONTH =====")
print(df["Date"].dt.month)

print("\n===== DAY =====")
print(df["Date"].dt.day)

# ============================================
# STATISTICS
# ============================================

print("\nSum:")
print(df["Income"].sum())

print("\nMean:")
print(df["Income"].mean())

print("\nMedian:")
print(df["Income"].median())

print("\nMin:")
print(df["Income"].min())

print("\nMax:")
print(df["Income"].max())

print("\nCount:")
print(df.count())

print("\nStd:")
print(df["Income"].std())

print("\nVariance:")
print(df["Income"].var())

# ============================================
# CORRELATION
# ============================================

print("\n===== CORRELATION =====")
print(df[["Age", "Income"]].corr())

# ============================================
# CUMULATIVE FUNCTIONS
# ============================================

print("\n===== CUMSUM =====")
print(df["Income"].cumsum())

print("\n===== CUMMAX =====")
print(df["Income"].cummax())

print("\n===== CUMMIN =====")
print(df["Income"].cummin())

# ============================================
# DUPLICATES
# ============================================

print("\n===== DUPLICATED =====") #true or false
print(df.duplicated())

print("\n===== DROP DUPLICATES =====")
print(df.drop_duplicates())

# ============================================
# SAMPLE
# ============================================

print("\n===== SAMPLE =====")
print(df.sample(2)) # returns two random rows,select random rows from a DataFrame. for testing ananylises

# ============================================
# TRANSPOSE
# ============================================

print("\n===== TRANSPOSE =====")
print(df.T)

# ============================================
# NUMPY ARRAY
# ============================================

print("\n===== TO NUMPY =====")
print(df.to_numpy())

# ============================================
# DICTIONARY
# ============================================

print("\n===== TO DICT =====")
print(df.to_dict())

# ============================================
# SAVE FILES
# ============================================

df.to_csv("output.csv", index=False)
df.to_excel("output.xlsx", index=False)
df.to_json("output.json")

print("\nFiles Saved Successfully!")
     
===== SERIES =====
0    10
1    20
2    30
3    40
dtype: int64

===== DATAFRAME =====
    Name   Age  Salary Department        Date
0  Kiran  20.0   25000         IT  2024-01-10
1  Rahul  25.0   30000         HR  2024-02-15
2   Aman  30.0   45000         IT  2024-03-20
3  Priya   NaN   50000    Finance  2024-04-25
4  Kiran  20.0   25000         IT  2024-01-10

===== HEAD =====
    Name   Age  Salary Department        Date
0  Kiran  20.0   25000         IT  2024-01-10
1  Rahul  25.0   30000         HR  2024-02-15
2   Aman  30.0   45000         IT  2024-03-20
3  Priya   NaN   50000    Finance  2024-04-25
4  Kiran  20.0   25000         IT  2024-01-10

===== TAIL =====
    Name   Age  Salary Department        Date
0  Kiran  20.0   25000         IT  2024-01-10
1  Rahul  25.0   30000         HR  2024-02-15
2   Aman  30.0   45000         IT  2024-03-20
3  Priya   NaN   50000    Finance  2024-04-25
4  Kiran  20.0   25000         IT  2024-01-10

===== INFO =====
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 5 entries, 0 to 4
Data columns (total 5 columns):
 #   Column      Non-Null Count  Dtype  
---  ------      --------------  -----  
 0   Name        5 non-null      object 
 1   Age         4 non-null      float64
 2   Salary      5 non-null      int64  
 3   Department  5 non-null      object 
 4   Date        5 non-null      object 
dtypes: float64(1), int64(1), object(3)
memory usage: 332.0+ bytes

===== DESCRIBE =====
             Age      Salary
count   4.000000      5.0000
mean   23.750000  35000.0000
std     4.787136  11726.0394
min    20.000000  25000.0000
25%    20.000000  25000.0000
50%    22.500000  30000.0000
75%    26.250000  45000.0000
max    30.000000  50000.0000

Shape: (5, 5)

Columns: Index(['Name', 'Age', 'Salary', 'Department', 'Date'], dtype='object')

Index: RangeIndex(start=0, stop=5, step=1)

===== SELECT COLUMN =====
0    Kiran
1    Rahul
2     Aman
3    Priya
4    Kiran
Name: Name, dtype: object

===== LOC =====
Name               Kiran
Age                 20.0
Salary             25000
Department            IT
Date          2024-01-10
Name: 0, dtype: object

Name and Salary Columns:
    Name  Salary
0  Kiran   25000
1  Rahul   30000
2   Aman   45000
3  Priya   50000
4  Kiran   25000

===== ILOC =====
Name               Kiran
Age                 20.0
Salary             25000
Department            IT
Date          2024-01-10
Name: 0, dtype: object

First 3 Rows & First 2 Columns:
    Name   Age
0  Kiran  20.0
1  Rahul  25.0
2   Aman  30.0

===== FILTER AGE > 25 =====
   Name   Age  Salary Department        Date
2  Aman  30.0   45000         IT  2024-03-20

===== BONUS COLUMN ADDED =====
    Name   Age  Salary Department        Date   Bonus
0  Kiran  20.0   25000         IT  2024-01-10  2500.0
1  Rahul  25.0   30000         HR  2024-02-15  3000.0
2   Aman  30.0   45000         IT  2024-03-20  4500.0
3  Priya   NaN   50000    Finance  2024-04-25  5000.0
4  Kiran  20.0   25000         IT  2024-01-10  2500.0

===== COLUMN RENAMED =====
    Name   Age  Income Department        Date   Bonus
0  Kiran  20.0   25000         IT  2024-01-10  2500.0
1  Rahul  25.0   30000         HR  2024-02-15  3000.0
2   Aman  30.0   45000         IT  2024-03-20  4500.0
3  Priya   NaN   50000    Finance  2024-04-25  5000.0
4  Kiran  20.0   25000         IT  2024-01-10  2500.0

===== BONUS DROPPED =====
    Name   Age  Income Department        Date
0  Kiran  20.0   25000         IT  2024-01-10
1  Rahul  25.0   30000         HR  2024-02-15
2   Aman  30.0   45000         IT  2024-03-20
3  Priya   NaN   50000    Finance  2024-04-25
4  Kiran  20.0   25000         IT  2024-01-10

===== DROP NA =====
    Name   Age  Income Department        Date
0  Kiran  20.0   25000         IT  2024-01-10
1  Rahul  25.0   30000         HR  2024-02-15
2   Aman  30.0   45000         IT  2024-03-20
4  Kiran  20.0   25000         IT  2024-01-10

===== SORT BY INCOME =====
    Name   Age  Income Department        Date
0  Kiran  20.0   25000         IT  2024-01-10
4  Kiran  20.0   25000         IT  2024-01-10
1  Rahul  25.0   30000         HR  2024-02-15
2   Aman  30.0   45000         IT  2024-03-20
3  Priya   NaN   50000    Finance  2024-04-25

===== SORT INDEX =====
    Name   Age  Income Department        Date
0  Kiran  20.0   25000         IT  2024-01-10
1  Rahul  25.0   30000         HR  2024-02-15
2   Aman  30.0   45000         IT  2024-03-20
3  Priya   NaN   50000    Finance  2024-04-25
4  Kiran  20.0   25000         IT  2024-01-10

===== ISNULL =====
    Name    Age  Income  Department   Date
0  False  False   False       False  False
1  False  False   False       False  False
2  False  False   False       False  False
3  False   True   False       False  False
4  False  False   False       False  False

===== NOTNULL =====
   Name    Age  Income  Department  Date
0  True   True    True        True  True
1  True   True    True        True  True
2  True   True    True        True  True
3  True  False    True        True  True
4  True   True    True        True  True

===== FILLNA =====
    Name    Age  Income Department        Date
0  Kiran  20.00   25000         IT  2024-01-10
1  Rahul  25.00   30000         HR  2024-02-15
2   Aman  30.00   45000         IT  2024-03-20
3  Priya  23.75   50000    Finance  2024-04-25
4  Kiran  20.00   25000         IT  2024-01-10

===== UNIQUE DEPARTMENTS =====
['IT' 'HR' 'Finance']

===== NUNIQUE =====
Name          4
Age           4
Income        4
Department    3
Date          4
dtype: int64

===== AGG =====
        Age    Income
min   20.00       NaN
max   30.00       NaN
mean  23.75   35000.0
sum     NaN  175000.0

===== GROUPBY =====
Department
Finance    50000.000000
HR         30000.000000
IT         31666.666667
Name: Income, dtype: float64

===== APPLY =====
    Name    Age  Income Department        Date
0  Kiran  20.00   26000         IT  2024-01-10
1  Rahul  25.00   31000         HR  2024-02-15
2   Aman  30.00   46000         IT  2024-03-20
3  Priya  23.75   51000    Finance  2024-04-25
4  Kiran  20.00   26000         IT  2024-01-10

===== JOIN =====
   A  B
0  1  4
1  2  5
2  3  6

===== MERGE =====
   ID Name  Salary
0   1    A   20000
1   2    B   30000
2   3    C   40000

===== CONCAT =====
   ID Name
0   1    A
1   2    B
2   3    C
0   1    A
1   2    B
2   3    C

===== PIVOT TABLE =====
                  Income
Department              
Finance     51000.000000
HR          31000.000000
IT          32666.666667

===== MELT =====
   ID variable value
0   1     Name     A
1   2     Name     B
2   3     Name     C

===== YEAR =====
0    2024
1    2024
2    2024
3    2024
4    2024
Name: Date, dtype: int32

===== MONTH =====
0    1
1    2
2    3
3    4
4    1
Name: Date, dtype: int32

===== DAY =====
0    10
1    15
2    20
3    25
4    10
Name: Date, dtype: int32

Sum:
180000

Mean:
36000.0

Median:
31000.0

Min:
26000

Max:
51000

Count:
Name          5
Age           5
Income        5
Department    5
Date          5
dtype: int64

Std:
11726.039399558575

Variance:
137500000.0

===== CORRELATION =====
             Age    Income
Age     1.000000  0.674966
Income  0.674966  1.000000

===== CUMSUM =====
0     26000
1     57000
2    103000
3    154000
4    180000
Name: Income, dtype: int64

===== CUMMAX =====
0    26000
1    31000
2    46000
3    51000
4    51000
Name: Income, dtype: int64

===== CUMMIN =====
0    26000
1    26000
2    26000
3    26000
4    26000
Name: Income, dtype: int64

===== DUPLICATED =====
0    False
1    False
2    False
3    False
4     True
dtype: bool

===== DROP DUPLICATES =====
    Name    Age  Income Department       Date
0  Kiran  20.00   26000         IT 2024-01-10
1  Rahul  25.00   31000         HR 2024-02-15
2   Aman  30.00   46000         IT 2024-03-20
3  Priya  23.75   51000    Finance 2024-04-25

===== SAMPLE =====
    Name   Age  Income Department       Date
4  Kiran  20.0   26000         IT 2024-01-10
2   Aman  30.0   46000         IT 2024-03-20

===== TRANSPOSE =====
                              0                    1                    2  \
Name                      Kiran                Rahul                 Aman   
Age                        20.0                 25.0                 30.0   
Income                    26000                31000                46000   
Department                   IT                   HR                   IT   
Date        2024-01-10 00:00:00  2024-02-15 00:00:00  2024-03-20 00:00:00   

                              3                    4  
Name                      Priya                Kiran  
Age                       23.75                 20.0  
Income                    51000                26000  
Department              Finance                   IT  
Date        2024-04-25 00:00:00  2024-01-10 00:00:00  

===== TO NUMPY =====
[['Kiran' 20.0 26000 'IT' Timestamp('2024-01-10 00:00:00')]
 ['Rahul' 25.0 31000 'HR' Timestamp('2024-02-15 00:00:00')]
 ['Aman' 30.0 46000 'IT' Timestamp('2024-03-20 00:00:00')]
 ['Priya' 23.75 51000 'Finance' Timestamp('2024-04-25 00:00:00')]
 ['Kiran' 20.0 26000 'IT' Timestamp('2024-01-10 00:00:00')]]

===== TO DICT =====
{'Name': {0: 'Kiran', 1: 'Rahul', 2: 'Aman', 3: 'Priya', 4: 'Kiran'}, 'Age': {0: 20.0, 1: 25.0, 2: 30.0, 3: 23.75, 4: 20.0}, 'Income': {0: 26000, 1: 31000, 2: 46000, 3: 51000, 4: 26000}, 'Department': {0: 'IT', 1: 'HR', 2: 'IT', 3: 'Finance', 4: 'IT'}, 'Date': {0: Timestamp('2024-01-10 00:00:00'), 1: Timestamp('2024-02-15 00:00:00'), 2: Timestamp('2024-03-20 00:00:00'), 3: Timestamp('2024-04-25 00:00:00'), 4: Timestamp('2024-01-10 00:00:00')}}

Files Saved Successfully!







graph


import matplolib.pyplot as plt 
plt.plot( a,e)
plt.xlable('name' , fontsize=13)
plt.lable('name ', fontsize=13)
plt.grid(true)

plt.show()