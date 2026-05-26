import os
import shutil
import pandas as pd
import sqlite3

# Define absolute paths
workspace_dir = r"c:\Users\perum\Favorites\Downloads\Data Engineering\Data Engineering\Phase_01_Data_Engineering\Day_02_Database_SQL_Visualization"
source_csv = r"C:\Users\perum\Favorites\Downloads\student_performance.csv"
dest_csv = os.path.join(workspace_dir, "student_performance.csv")
db_path = os.path.join(workspace_dir, "student_performance.db")

print("="*60)
print("             DATABASE SETUP & INGESTION")
print("="*60)

# Step 1: Copy CSV file to workspace if it doesn't exist
if not os.path.exists(dest_csv):
    if os.path.exists(source_csv):
        print(f"Copying dataset from {source_csv} to {dest_csv}...")
        shutil.copy(source_csv, dest_csv)
        print("Dataset copied successfully.")
    else:
        print(f"Error: Source dataset not found at {source_csv}")
        exit(1)
else:
    print(f"Dataset already exists in workspace: {dest_csv}")

# Step 2: Load the CSV data using Pandas
print("Loading data into Pandas DataFrame...")
df = pd.read_csv(dest_csv)

# Print basic info
print(f"Successfully loaded {len(df)} records with {len(df.columns)} columns.")

# Step 3: Establish connection to SQLite database
print(f"Connecting to SQLite database at {db_path}...")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Step 4: Drop table if it exists to ensure a clean slate
cursor.execute("DROP TABLE IF EXISTS students;")

# Step 5: Write the DataFrame to the SQLite database
# We define clean SQLite data types
print("Creating 'students' table and writing records...")
df.to_sql('students', conn, if_exists='replace', index=False, dtype={
    'student_id': 'INTEGER PRIMARY KEY',
    'name': 'TEXT',
    'age': 'INTEGER',
    'gender': 'TEXT',
    'department': 'TEXT',
    'semester': 'INTEGER',
    'math_score': 'INTEGER',
    'science_score': 'INTEGER',
    'english_score': 'INTEGER',
    'programming_score': 'INTEGER',
    'attendance_percentage': 'REAL',
    'city': 'TEXT',
    'admission_year': 'INTEGER'
})

# Verify record count
cursor.execute("SELECT COUNT(*) FROM students;")
record_count = cursor.fetchone()[0]
print(f"Verification successful: {record_count} records inserted into 'students' table.")

# Commit and close
conn.commit()
conn.close()

print("="*60)
print("            DATABASE SETUP COMPLETED")
print("="*60)
