
import sqlite3

# Connect to database
conn = sqlite3.connect("tasks.db")

# Create cursor allows us to execute sql commands
cursor = conn.cursor()

# Insert a new task
cursor.execute(
    "INSERT INTO tasks (title, status) VALUES (?, ?)",
    ("Complete DBMS Assignment", "todo")
)

# Save changes
conn.commit()

print("Task added successfully!")

# Close connection
conn.close()
