import sqlite3
import pandas as pd

# Extract
df = pd.read_csv("students.csv")

# Transform: drop repeated IDs and missing marks, add result
df = df.drop_duplicates(subset="student_id").dropna(subset=["marks"])
df["result"] = df["marks"].apply(lambda m: "Pass" if m >= 40 else "Fail")

# Load
with sqlite3.connect("students.db") as con:
    df.to_sql("students", con, if_exists="replace", index=False)
    query = """SELECT branch, COUNT(*) AS students,
               ROUND(AVG(marks), 1) AS avg_marks,
               ROUND(AVG(attendance), 1) AS avg_attendance
               FROM students GROUP BY branch"""
    print(pd.read_sql(query, con).to_string(index=False))
con.close()
