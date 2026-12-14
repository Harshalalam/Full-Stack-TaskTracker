
import sqlite3

conn = sqlite3.connect("tasks.db")

cursor = conn.cursor()

# Get all tasks
cursor.execute("SELECT * FROM tasks")

# Fetch all records
tasks = cursor.fetchall()

# Display tasks
for task in tasks:
    print(task)

conn.close()
