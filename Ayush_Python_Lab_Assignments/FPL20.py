import pandas as pd

# Read the number of student records
n = int(input())

records = []
for _ in range(n):
    name, marks, attendance = input().split()
    records.append({
        "Name": name,
        "Marks": float(marks),
        "Attendance": float(attendance)
    })

# Create a DataFrame
df = pd.DataFrame(records)

# A student is eligible when marks >= 60 and attendance >= 75
eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

# Sort by marks descending, then name alphabetically
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    print("Eligible Students:")
    print("Name Marks Attendance")
    for _, row in eligible.iterrows():
        print(
            row["Name"],
            f'{row["Marks"]:g}',
            f'{row["Attendance"]:g}'
        )

print("Total Eligible:", len(eligible))
