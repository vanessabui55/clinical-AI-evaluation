# Introductory SQL filtering exercises, applied to our own clinical_cases.csv.
# sqlite3 is a standard library module (built into Python, no pip install needed) that lets us
# run real SQL queries against a small, file-based database — perfect for learning without
# setting up a full database server.

import os
import sqlite3

import pandas as pd

script_dir = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(script_dir, "..", "data") # clinical_cases.csv now lives in data/, one level up from this learning_exercises/ folder.
df = pd.read_csv(os.path.join(data_dir, "clinical_cases.csv"))

# -----------------------
# Step 1: Load our CSV data into a SQL table.
# ":memory:" creates a temporary database that lives only in RAM for this run — nothing is
# saved to disk, which is ideal while we're just practicing queries.

connection = sqlite3.connect(":memory:")

# df.to_sql() takes our pandas dataframe and writes it into a SQL table named "cases" inside
# that in-memory database. index=False means we don't also save pandas' row-number index as a column.
df.to_sql("cases", connection, index=False)

# -----------------------
# Step 2: SELECT * — view everything in the table (equivalent to print(df) in pandas).

all_cases = pd.read_sql_query("SELECT * FROM cases;", connection)
print("All cases:")
print(all_cases)

# -----------------------
# Step 3: WHERE — filter for incorrect cases (mirrors the roadmap's example query:
# "SELECT * FROM evaluation_results WHERE correct = 0;"). Our CSV doesn't have a ready-made
# "correct" column, so we filter directly by comparing expected vs. ai_response.

incorrect_cases_sql = pd.read_sql_query(
    "SELECT * FROM cases WHERE expected != ai_response;", connection
)
print("\nIncorrect cases (SQL WHERE filter):")
print(incorrect_cases_sql)

# Sanity check: this should match the same rows (and the same count) as
# incorrect_cases = df[df['is_correct'] == False] in analyze_cases.py.
print(f"\nIncorrect case count (SQL): {len(incorrect_cases_sql)}")

# -----------------------
# Step 4: WHERE with a single category — e.g. only look at Medication cases.

medication_cases = pd.read_sql_query(
    "SELECT * FROM cases WHERE category = 'Medication';", connection
)
print("\nMedication cases only:")
print(medication_cases)

# -----------------------
# Step 5: GROUP BY + COUNT — count incorrect cases per category.
# This is the SQL equivalent of df.groupby('category')['is_correct'].mean() in analyze_cases.py,
# just counting instead of averaging.

incorrect_by_category = pd.read_sql_query(
    """
    SELECT category, COUNT(*) AS incorrect_count
    FROM cases
    WHERE expected != ai_response
    GROUP BY category;
    """,
    connection,
)
print("\nIncorrect case count by category:")
print(incorrect_by_category)

# -----------------------
# Step 6: Case-insensitive filtering using SQL's LOWER() function — the SQL equivalent of
# df["expected"].str.strip().str.lower() in analyze_cases.py's Step D.

case_insensitive_matches = pd.read_sql_query(
    """
    SELECT *
    FROM cases
    WHERE LOWER(TRIM(expected)) = LOWER(TRIM(ai_response));
    """,
    connection,
)
print(f"\nCase-insensitive match count (SQL): {len(case_insensitive_matches)}")

# Always close the connection when done, to free up the resource.
connection.close()
