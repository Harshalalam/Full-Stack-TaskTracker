
from flask import Flask, jsonify, request, render_template
from database import get_db_connection
from datetime import datetime

app = Flask(__name__)


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# VALIDATION FUNCTION
def validate_task(data):

    if not isinstance(data, dict):
        return "Invalid JSON data"

    title = data.get("title")

    if "title" in data:
        if not isinstance(title, str) or not title.strip():
            return "Title is required"

        if len(title) > 100:
            return "Title cannot exceed 100 characters"

    if "description" in data:
        description = data["description"]

        if not isinstance(description, str):
            return "Description must be text"

        if len(description) > 500:
            return "Description cannot exceed 500 characters"

    if "status" in data:
        if data["status"] not in ["todo", "in_progress", "done"]:
            return "Invalid status"

    if "priority" in data:
        if data["priority"] not in ["low", "medium", "high"]:
            return "Invalid priority"

    if "dueDate" in data and data["dueDate"] is not None:
        try:
            datetime.strptime(data["dueDate"], "%Y-%m-%d")
        except (ValueError, TypeError):
            return "Due date must be YYYY-MM-DD"

    return None


# GET API - VIEW AND FILTER TASKS
@app.route("/api/tasks", methods=["GET"])
def get_tasks():

    status = request.args.get("status")
    sort_by = request.args.get("sort_by")

    if status and status not in ["todo", "in_progress", "done"]:
        return jsonify({"error": "Invalid status"}), 400

    if sort_by and sort_by not in ["dueDate", "priority"]:
        return jsonify({"error": "Invalid sort field"}), 400

    conn = get_db_connection()

    query = "SELECT * FROM tasks"
    values = []

    if status:
        query += " WHERE status = ?"
        values.append(status)

    if sort_by == "dueDate":
        query += " ORDER BY dueDate IS NULL, dueDate ASC"

    elif sort_by == "priority":
        query += """
            ORDER BY
            CASE priority
                WHEN 'high' THEN 1
                WHEN 'medium' THEN 2
                WHEN 'low' THEN 3
            END
        """

    tasks = conn.execute(query, values).fetchall()

    conn.close()

    return jsonify([dict(task) for task in tasks])


# POST API - CREATE TASK
@app.route("/api/tasks", methods=["POST"])
def add_task():

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    error = validate_task(data)

    if error:
        return jsonify({"error": error}), 400

    title = data["title"].strip()
    description = data.get("description", "")
    status = data.get("status", "todo")
    priority = data.get("priority", "medium")
    due_date = data.get("dueDate")

    conn = get_db_connection()

    cursor = conn.execute("""
        INSERT INTO tasks
        (title, description, status, priority, dueDate,
         createdAt, updatedAt)
        VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
    """, (title, description, status, priority, due_date))

    conn.commit()

    task_id = cursor.lastrowid

    task = conn.execute(
        "SELECT * FROM tasks WHERE id = ?", (task_id,)
    ).fetchone()

    conn.close()

    return jsonify({
        "message": "Task added successfully!",
        "task": dict(task)
    }), 201


# PUT API - UPDATE TASK
@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Invalid JSON data"}), 400

    error = validate_task(data)

    if error:
        return jsonify({"error": error}), 400

    conn = get_db_connection()

    existing = conn.execute(
        "SELECT * FROM tasks WHERE id = ?", (task_id,)
    ).fetchone()

    if existing is None:
        conn.close()
        return jsonify({"error": "Task not found"}), 404

    title = data.get("title", existing["title"])
    description = data.get("description", existing["description"])
    status = data.get("status", existing["status"])
    priority = data.get("priority", existing["priority"])
    due_date = data.get("dueDate", existing["dueDate"])

    conn.execute("""
        UPDATE tasks
        SET title = ?,
            description = ?,
            status = ?,
            priority = ?,
            dueDate = ?,
            updatedAt = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (title, description, status, priority, due_date, task_id))

    conn.commit()

    task = conn.execute(
        "SELECT * FROM tasks WHERE id = ?", (task_id,)
    ).fetchone()

    conn.close()

    return jsonify({
        "message": "Task updated successfully!",
        "task": dict(task)
    })


# DELETE API - DELETE TASK
@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    conn = get_db_connection()

    cursor = conn.execute(
        "DELETE FROM tasks WHERE id = ?", (task_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Task not found"}), 404

    conn.close()

    return jsonify({
        "message": "Task deleted successfully!"
    })


if __name__ == "__main__":
    app.run(debug=True)
