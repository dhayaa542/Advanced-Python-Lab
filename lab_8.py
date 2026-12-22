import pandas as pd

data = {                                                     # sample dataset
    "Name": ["Arun", "Meera", "Rahul", "Priya", "Karthik", "Divya",
             "Vikram", "Sneha", "Ajay", "Nisha", "Meera"],
    "Department": ["CS", "IT", "CS", "ECE", "CS", "IT",
                   "ECE", "CS", "IT", "CS", "IT"],
    "Marks": [85, 78, 92, None, 67, 88, 74, 81, None, 95, 78],
    "Attendance": [90, 85, None, 75, 80, 92, None, 88, 70, 95, 85]
}
df = pd.DataFrame(data)                                      # create DataFrame

print("1. Complete dataset:\n", df)
print("\n2. Name and Marks:\n", df[["Name", "Marks"]])
print("\n3. First 5 records:\n", df.iloc[0:5])               # iloc[]
print("\n4. Marks > 75:\n", df[df["Marks"] > 75])
print("\n5. CS students with marks > 80:\n", df[(df["Department"] == "CS") & (df["Marks"] > 80)])

df["Bonus"] = df["Marks"] + 5                                # new column
print("\n6. With Bonus column:\n", df)

def grade(m):                                                # grade rules
    if m >= 90: return "A"
    elif m >= 80: return "B"
    elif m >= 70: return "C"
    else: return "D"

df["Grade"] = df["Marks"].apply(grade)
print("\n7. With Grade column:\n", df)

print("\n8. Missing values in each column:\n", df.isnull().sum())

df["Marks"] = df["Marks"].fillna(df["Marks"].mean())         # fill with mean
print("\n9. Missing Marks replaced:\n", df)

df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean().round(1))
df["Bonus"] = df["Marks"] + 5                                # recalculate after filling
df["Grade"] = df["Marks"].apply(grade)
print("\n10. Missing Attendance replaced:\n", df)

print("\n11. Sorted by Marks (high to low):\n", df.sort_values("Marks", ascending=False))
print("\n12. Average marks per department:\n", df.groupby("Department")["Marks"].mean())

df = df.drop_duplicates()                                    # remove duplicates
print("\n13. After removing duplicates:\n", df)
#python lab_8.py