import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Define absolute paths
workspace_dir = r"c:\Users\perum\Favorites\Downloads\Data Engineering\Data Engineering\Phase_01_Data_Engineering\Day_02_Database_SQL_Visualization"
db_path = os.path.join(workspace_dir, "student_performance.db")

print("="*70)
# Terminal headers
print("              PRACTICE QUESTIONS - DAY 2 SOLUTIONS")
print("="*70)
print()

# Establish DB connection
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# ---------------------------------------------------------
# Question 1: SQL query to find avg programming score for female students
# ---------------------------------------------------------
print("--- Question 1: Average Programming Score for Female Students ---")
q1 = "SELECT AVG(programming_score) AS avg_prog_female FROM students WHERE gender = 'Female';"
cursor.execute(q1)
avg_prog_female = cursor.fetchone()[0]

print(f"SQL Query:\n   {q1}")
print(f"Result:\n   Average Programming Score: {avg_prog_female:.2f}")
print("-" * 70)
print()


# ---------------------------------------------------------
# Question 2: Difference between WHERE and HAVING + Examples
# ---------------------------------------------------------
print("--- Question 2: WHERE vs HAVING Clause ---")
explanation = """
Difference:
- WHERE: Filters individual rows BEFORE any grouping (GROUP BY) takes place. It cannot use aggregate functions (like SUM, AVG, COUNT).
- HAVING: Filters group summaries AFTER grouping (GROUP BY) has been applied. It is designed to work with aggregate functions.
"""
print(explanation.strip())

# WHERE Example query
q2_where = "SELECT student_id, name, department, math_score FROM students WHERE department = 'Electronics';"
df_where = pd.read_sql_query(q2_where, conn)

# HAVING Example query
q2_having = """
SELECT department, AVG(math_score) AS avg_math
FROM students
GROUP BY department
HAVING AVG(math_score) > 75;
"""
df_having = pd.read_sql_query(q2_having, conn)

print(f"\nExample of WHERE (Filtering Electronics department only):\nQuery:\n   {q2_where}")
print("Result (first 3 rows):")
print(df_where.head(3).to_string(index=False))

print(f"\nExample of HAVING (Filtering departments with avg math score > 75):\nQuery:{q2_having}")
print("Result:")
print(df_having.to_string(index=False))
print("-" * 70)
print()


# ---------------------------------------------------------
# Question 3: SQL query to find departments with average attendance > 85%
# ---------------------------------------------------------
print("--- Question 3: Departments with Average Attendance Above 85% ---")
q3 = """
SELECT department, AVG(attendance_percentage) AS avg_attendance
FROM students
GROUP BY department
HAVING AVG(attendance_percentage) > 85
ORDER BY avg_attendance DESC;
"""
df_q3 = pd.read_sql_query(q3, conn)

print(f"SQL Query:\n{q3.strip()}")
print("Result:")
print(df_q3.to_string(index=False))
print("-" * 70)
print()


# ---------------------------------------------------------
# Question 4: What does pd.read_sql_query() return? Required arguments?
# ---------------------------------------------------------
print("--- Question 4: Understanding pd.read_sql_query() ---")
q4_answer = """
Returns:
- A pandas DataFrame containing the tabular result set of the SQL query.

Required Arguments:
1. sql: A string containing the SQL query to execute, or a SQLAlchemy Selectable.
2. con: A database connection object (e.g. sqlite3.Connection or SQLAlchemy connection/engine).
"""
print(q4_answer.strip())
print("-" * 70)
print()


# ---------------------------------------------------------
# Question 5: Modify Chart 1 to show average PROGRAMMING scores instead of math
# ---------------------------------------------------------
print("--- Question 5: Modifying Chart 1 (Average Programming Score by Dept) ---")
q5 = """
SELECT department, AVG(programming_score) AS avg_programming
FROM students
GROUP BY department
ORDER BY avg_programming DESC;
"""
df_q5 = pd.read_sql_query(q5, conn)

print(f"SQL Query to fetch modified chart data:\n{q5.strip()}")
print("Result:")
print(df_q5.to_string(index=False))

# Premium standby chart generation
print("\nGenerating stand-alone chart: programming_avg_by_dept.png...")

# Colors and aesthetics setup
bg_color = '#11111B'
card_color = '#1E1E2E'
text_color = '#CDD6F4'
title_color = '#F5E0DC'
grid_color = '#313244'
bar_color = '#A6E3A1'  # Soft mint green

plt.rcParams['text.color'] = text_color
plt.rcParams['axes.labelcolor'] = text_color
plt.rcParams['xtick.color'] = text_color
plt.rcParams['ytick.color'] = text_color
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Inter', 'Segoe UI', 'DejaVu Sans', 'Arial']

fig, ax = plt.subplots(figsize=(10, 7), facecolor=bg_color)
ax.set_facecolor(card_color)
ax.grid(color=grid_color, linestyle='--', alpha=0.5, zorder=0)

bars = ax.bar(df_q5['department'], df_q5['avg_programming'], 
              color=bar_color, edgecolor=bg_color, linewidth=1.2, width=0.45, zorder=3)

# Style standalone chart
ax.set_title("Average Programming Score by Department", color=title_color, fontsize=16, fontweight='bold', pad=20)
ax.set_ylabel("Average Programming Score", fontsize=12, labelpad=15)
ax.set_xlabel("Department", fontsize=12, labelpad=15)
ax.set_ylim(0, 100)

# Value annotations
for bar in bars:
    yval = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2.0, yval + 2, f"{yval:.2f}", 
             ha='center', va='bottom', fontsize=11, fontweight='bold', color=text_color)

plt.tight_layout()
output_chart_path = os.path.join(workspace_dir, "programming_avg_by_dept.png")
plt.savefig(output_chart_path, dpi=200, facecolor=bg_color)
plt.close()

print(f"Success! Standalone programming chart saved at: {output_chart_path}")
conn.close()
print("="*70)
