
import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute(
    "DELETE FROM tasks WHERE id = ?",
    (1,)
)

conn.commit()
print("Task deleted successfully!")

conn.close()
