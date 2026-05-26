import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. Database Connection & Setup
# ---------------------------------------------------------
workspace_dir = r"c:\Users\perum\Favorites\Downloads\Data Engineering\Data Engineering\Phase_01_Data_Engineering\Day_02_Database_SQL_Visualization"
db_path = os.path.join(workspace_dir, "student_performance.db")

if not os.path.exists(db_path):
    print(f"Error: Database not found at {db_path}. Please run db_setup.py first.")
    exit(1)

conn = sqlite3.connect(db_path)

# ---------------------------------------------------------
# 2. Extract Data via SQL Queries
# ---------------------------------------------------------
print("Executing SQL queries to retrieve data...")

# Panel 1: Avg Math Score by Department
q_panel1 = """
SELECT department, AVG(math_score) AS avg_math
FROM students
GROUP BY department
ORDER BY avg_math DESC;
"""
df_panel1 = pd.read_sql_query(q_panel1, conn)

# Panel 2: Student Count by Department
q_panel2 = """
SELECT department, COUNT(*) AS student_count
FROM students
GROUP BY department
ORDER BY student_count DESC;
"""
df_panel2 = pd.read_sql_query(q_panel2, conn)

# Panel 3: Top 8 Students by Total Score
q_panel3 = """
SELECT name, department, (math_score + science_score + english_score + programming_score) AS total_score
FROM students
ORDER BY total_score DESC
LIMIT 8;
"""
df_panel3 = pd.read_sql_query(q_panel3, conn)

# Panel 4: Gender-wise Average Attendance
q_panel4 = """
SELECT gender, AVG(attendance_percentage) AS avg_attendance
FROM students
GROUP BY gender;
"""
df_panel4 = pd.read_sql_query(q_panel4, conn)

conn.close()
print("Data extraction complete.")

# ---------------------------------------------------------
# 3. Create Premium Matplotlib Dashboard
# ---------------------------------------------------------
print("Generating high-end visualization dashboard...")

# Establish beautiful modern color palette (Nordic / Catppuccin inspired dark theme)
bg_color = '#11111B'        # Deep dark blue/charcoal background
card_color = '#1E1E2E'      # Sleek card background
text_color = '#CDD6F4'      # Soft off-white for body text
title_color = '#F5E0DC'     # Warm light rose for titles
grid_color = '#313244'      # Low-contrast grey for gridlines

# Colors for charts
palette = ['#89B4FA', '#A6E3A1', '#FAB387', '#CBA6F7', '#F5C2E7', '#F9E2AF']

# Configure matplotlib global style parameters for a professional feel
plt.rcParams['text.color'] = text_color
plt.rcParams['axes.labelcolor'] = text_color
plt.rcParams['xtick.color'] = text_color
plt.rcParams['ytick.color'] = text_color
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Inter', 'Segoe UI', 'DejaVu Sans', 'Arial']

# Initialize a 2x2 Subplot Layout
fig, axs = plt.subplots(2, 2, figsize=(18, 14), facecolor=bg_color)
fig.suptitle("STUDENT PERFORMANCE & ATTENDANCE DASHBOARD", 
             color=title_color, fontsize=24, fontweight='bold', y=0.96)
fig.text(0.5, 0.92, "Day 2 Mini Project - Powered by SQLite & Matplotlib", 
         color='#A6ADC8', fontsize=12, ha='center', style='italic')

# ── Panel 1 (Top-Left): Avg Math by Department - BAR Chart ──
ax1 = axs[0, 0]
ax1.set_facecolor(card_color)
ax1.grid(color=grid_color, linestyle='--', alpha=0.5, zorder=0)

bars1 = ax1.bar(df_panel1['department'], df_panel1['avg_math'], 
                color=palette[:len(df_panel1)], edgecolor=bg_color, linewidth=1.2, width=0.5, zorder=3)

# Style panel 1 titles and labels
ax1.set_title("Average Math Score by Department", color=title_color, fontsize=14, fontweight='semibold', pad=15)
ax1.set_ylabel("Average Score", fontsize=11, labelpad=10)
ax1.set_ylim(0, 100)

# Annotate bars with values
for bar in bars1:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2.0, yval + 2, f"{yval:.2f}", 
             ha='center', va='bottom', fontsize=10, fontweight='bold', color=text_color)

# ── Panel 2 (Top-Right): Student Count Pie Chart (Donut Style) ──
ax2 = axs[0, 1]
ax2.set_facecolor(card_color)

# Generate beautiful donut pie chart
wedges, texts, autotexts = ax2.pie(df_panel2['student_count'], 
                                  labels=df_panel2['department'], 
                                  autopct='%1.1f%%', 
                                  startangle=140, 
                                  colors=palette[:len(df_panel2)],
                                  textprops={'color': text_color, 'fontsize': 11},
                                  wedgeprops={'width': 0.35, 'edgecolor': bg_color, 'linewidth': 2},
                                  pctdistance=0.78,
                                  explode=[0.02] * len(df_panel2))

# Make percent labels bold
for autotext in autotexts:
    autotext.set_fontweight('bold')
    autotext.set_color('#11111B')

# Draw a premium center details text in the donut hole
total_students = df_panel2['student_count'].sum()
ax2.text(0, 0, f"TOTAL\n{total_students}\nStudents", 
         ha='center', va='center', fontsize=14, fontweight='bold', color=title_color)

ax2.set_title("Student Distribution by Department", color=title_color, fontsize=14, fontweight='semibold', pad=15)

# ── Panel 3 (Bottom-Left): Top 8 Students Horizontal Bar ──
ax3 = axs[1, 0]
ax3.set_facecolor(card_color)
ax3.grid(color=grid_color, linestyle='--', alpha=0.5, zorder=0)

# Sort ascending for horizontal bar (so highest is at top)
df_panel3_sorted = df_panel3.sort_values(by='total_score', ascending=True)

# Generate labels combining name and department
y_labels = [f"{row['name']} ({row['department'][:4]}. )" for _, row in df_panel3_sorted.iterrows()]

bars3 = ax3.barh(y_labels, df_panel3_sorted['total_score'], 
                 color='#CBA6F7', edgecolor=bg_color, linewidth=1.2, height=0.6, zorder=3)

# Style panel 3 titles and labels
ax3.set_title("Top 8 Students by Total Score", color=title_color, fontsize=14, fontweight='semibold', pad=15)
ax3.set_xlabel("Total Score (Max 400)", fontsize=11, labelpad=10)
ax3.set_xlim(0, 420)

# Annotate horizontal bars with scores
for bar in bars3:
    xval = bar.get_width()
    ax3.text(xval + 8, bar.get_y() + bar.get_height()/2.0, f"{int(xval)}", 
             ha='left', va='center', fontsize=10, fontweight='bold', color=text_color)

# ── Panel 4 (Bottom-Right): Gender Avg Attendance Bar ──
ax4 = axs[1, 1]
ax4.set_facecolor(card_color)
ax4.grid(color=grid_color, linestyle='--', alpha=0.5, zorder=0)

gender_colors = ['#F5C2E7', '#89B4FA'] # Female (Pink), Male (Blue)
bars4 = ax4.bar(df_panel4['gender'], df_panel4['avg_attendance'], 
                color=gender_colors, edgecolor=bg_color, linewidth=1.2, width=0.4, zorder=3)

# Style panel 4 titles and labels
ax4.set_title("Gender-wise Average Attendance Percentage", color=title_color, fontsize=14, fontweight='semibold', pad=15)
ax4.set_ylabel("Attendance Percentage (%)", fontsize=11, labelpad=10)
ax4.set_ylim(0, 100)

# Draw a premium benchmark reference line at 75% and 85%
ax4.axhline(85, color='#F38BA8', linestyle=':', linewidth=1.5, alpha=0.8, zorder=4)
ax4.text(-0.45, 86, "Target Attendance Benchmark (85%)", color='#F38BA8', fontsize=9, fontweight='semibold')

# Annotate bars with attendance
for bar in bars4:
    yval = bar.get_height()
    ax4.text(bar.get_x() + bar.get_width()/2.0, yval + 2, f"{yval:.2f}%", 
             ha='center', va='bottom', fontsize=11, fontweight='bold', color=text_color)

# Adjust layout padding
plt.subplots_adjust(top=0.88, bottom=0.08, left=0.08, right=0.92, hspace=0.28, wspace=0.22)

# Save the premium dashboard as high-res image
output_path = os.path.join(workspace_dir, "student_dashboard.png")
plt.savefig(output_path, dpi=200, facecolor=bg_color)
plt.close()

print(f"Success! Dashboard visualization saved at: {output_path}")
print("="*60)
