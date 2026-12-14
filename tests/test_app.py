import sqlite3
import pytest
import app as task_app


# Create a separate test database
@pytest.fixture
def client(tmp_path, monkeypatch):

    db_path = tmp_path / "test.db"

    def get_test_connection():
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        return conn

    # Use test database instead of real database
    monkeypatch.setattr(
        task_app, "get_db_connection", get_test_connection
    )

    # Create tasks table
    conn = get_test_connection()

    conn.execute("""
        CREATE TABLE tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'todo',
            priority TEXT DEFAULT 'medium',
            dueDate TEXT,
            createdAt TEXT,
            updatedAt TEXT
        )
    """)

    conn.commit()
    conn.close()

    task_app.app.config["TESTING"] = True

    with task_app.app.test_client() as test_client:
        yield test_client


# Test 1: GET API
def test_get_tasks(client):

    response = client.get("/api/tasks")

    assert response.status_code == 200
    assert response.json == []


# Test 2: POST API
def test_add_task(client):

    response = client.post(
        "/api/tasks",
        json={
            "title": "Learn Pytest"
        }
    )

    assert response.status_code == 201
    assert response.json["task"]["title"] == "Learn Pytest"
    assert response.json["task"]["priority"] == "medium"
    assert response.json["task"]["status"] == "todo"


# Test 3: PUT API
def test_update_task(client):

    # First create a task
    response = client.post(
        "/api/tasks",
        json={"title": "Learn Python"}
    )

    task_id = response.json["task"]["id"]

    # Update the task
    response = client.put(
        f"/api/tasks/{task_id}",
        json={"status": "done"}
    )

    assert response.status_code == 200
    assert response.json["task"]["status"] == "done"


# Test 4: DELETE API
def test_delete_task(client):

    # First create a task
    response = client.post(
        "/api/tasks",
        json={"title": "Learn Flask"}
    )

    task_id = response.json["task"]["id"]

    # Delete the task
    response = client.delete(
        f"/api/tasks/{task_id}"
    )

    assert response.status_code == 200

    # Check whether task was deleted
    response = client.get("/api/tasks")

    assert response.json == []


# Test 5: Invalid priority
def test_invalid_priority(client):

    response = client.post(
        "/api/tasks",
        json={
            "title": "Test Task",
            "priority": "urgent"
        }
    )

    assert response.status_code == 400
    assert response.json["error"] == "Invalid priority"


# Test 6: Invalid status
def test_invalid_status(client):

    response = client.post(
        "/api/tasks",
        json={
            "title": "Test Task",
            "status": "pending"
        }
    )

    assert response.status_code == 400
    assert response.json["error"] == "Invalid status"

# Test 7: Filter tasks by status
def test_filter_tasks_by_status(client):

    # Create first task
    client.post("/api/tasks", json={
        "title": "Learn Python",
        "status": "todo"
    })

    # Create second task
    client.post("/api/tasks", json={
        "title": "Complete Assignment",
        "status": "done"
    })

    # Filter completed tasks
    response = client.get("/api/tasks?status=done")

    assert response.status_code == 200
    assert len(response.json) == 1
    assert response.json[0]["title"] == "Complete Assignment"


# Test 8: Sort tasks by priority
def test_sort_tasks_by_priority(client):

    # Create low priority task
    client.post("/api/tasks", json={
        "title": "Low Task",
        "priority": "low"
    })

    # Create high priority task
    client.post("/api/tasks", json={
        "title": "High Task",
        "priority": "high"
    })

    # Create medium priority task
    client.post("/api/tasks", json={
        "title": "Medium Task",
        "priority": "medium"
    })

    # Request sorted tasks
    response = client.get("/api/tasks?sort_by=priority")

    assert response.status_code == 200

    # Check priority order
    assert response.json[0]["priority"] == "high"
    assert response.json[1]["priority"] == "medium"
    assert response.json[2]["priority"] == "low"

# Test 9: Sort tasks by due date
def test_sort_tasks_by_due_date(client):

    # Create tasks in random order
    client.post("/api/tasks", json={
        "title": "Task A",
        "dueDate": "2026-12-25"
    })

    client.post("/api/tasks", json={
        "title": "Task B",
        "dueDate": "2026-12-18"
    })

    client.post("/api/tasks", json={
        "title": "Task C",
        "dueDate": "2026-12-22"
    })

    # Request sorted tasks
    response = client.get("/api/tasks?sort_by=dueDate")

    assert response.status_code == 200

    # Check date order
    assert response.json[0]["title"] == "Task B"
    assert response.json[1]["title"] == "Task C"
    assert response.json[2]["title"] == "Task A"
