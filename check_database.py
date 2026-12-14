
from database import get_db_connection

conn = get_db_connection()

columns = conn.execute("PRAGMA table_info(tasks)").fetchall()

print("Tasks table columns:")

for column in columns:
    print(column["name"])

conn.close()
