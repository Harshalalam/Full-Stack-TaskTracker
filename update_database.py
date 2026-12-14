
from database import get_db_connection

conn = get_db_connection()

# Check which columns already exist
columns = [
    row["name"]
    for row in conn.execute("PRAGMA table_info(tasks)").fetchall()
]

# Add missing columns
if "description" not in columns:
    conn.execute("ALTER TABLE tasks ADD COLUMN description TEXT")

if "priority" not in columns:
    conn.execute(
        "ALTER TABLE tasks ADD COLUMN priority TEXT NOT NULL DEFAULT 'medium'"
    )

if "dueDate" not in columns:
    conn.execute("ALTER TABLE tasks ADD COLUMN dueDate TEXT")

if "createdAt" not in columns:
    conn.execute("ALTER TABLE tasks ADD COLUMN createdAt TEXT")

if "updatedAt" not in columns:
    conn.execute("ALTER TABLE tasks ADD COLUMN updatedAt TEXT")

# Add timestamps to existing tasks
conn.execute("""
    UPDATE tasks
    SET createdAt = CURRENT_TIMESTAMP,
        updatedAt = CURRENT_TIMESTAMP
    WHERE createdAt IS NULL OR updatedAt IS NULL
""")

conn.commit()
conn.close()

print("Database updated successfully!")
