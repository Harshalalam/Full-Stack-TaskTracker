# Full-Stack Task Tracker

A full-stack web application that helps users manage their daily tasks efficiently. Users can create, view, update, delete, filter, and sort tasks through a simple and user-friendly interface.

## 🚀 Features

- **Create Tasks:** Add tasks with a title, description, priority, and due date.
- **View Tasks:** Display all tasks stored in the database.
- **Update Tasks:** Edit task details and update their status.
- **Delete Tasks:** Remove tasks when they are no longer needed.
- **Task Status:** Track tasks using three statuses:
  - `todo`
  - `in_progress`
  - `done`
- **Priority Management:** Assign priorities:
  - `low`
  - `medium`
  - `high`
- **Filter Tasks:** Filter tasks based on their status.
- **Sort Tasks:** Sort tasks by priority and due date.
- **Data Validation:** Validate task information before saving.
- **Database Integration:** Store tasks persistently using SQLite.
- **Automated Testing:** Test application functionality using Pytest.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework and REST API |
| SQLite | Database management |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend interactions and API requests |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
Full-Stack_TaskTracker/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── tests/
│   └── test_app.py
│
├── check_database.py
├── update_database.py
├── delete_database.py
├── test_connection.py
├── test_database.py
└── view_database.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project directory

```bash
cd Full-Stack_TaskTracker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Linux / macOS:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000/
```

## 🔗 API Documentation

The application provides the following REST API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks` | Retrieve all tasks |
| POST | `/api/tasks` | Create a new task |
| PUT | `/api/tasks/<id>` | Update an existing task |
| DELETE | `/api/tasks/<id>` | Delete a task |

### Filter tasks by status

```http
GET /api/tasks?status=todo
```

### Sort tasks by priority

```http
GET /api/tasks?sort_by=priority
```

### Sort tasks by due date

```http
GET /api/tasks?sort_by=dueDate
```

### Example: Create a task

**Request:**

```json
{
  "title": "Complete Python Assignment",
  "description": "Practice Flask and SQLite",
  "priority": "high",
  "dueDate": "2026-12-20"
}
```

**Supported task statuses:** `todo`, `in_progress`, `done`.

**Supported priorities:** `low`, `medium`, `high`.

## 🧪 Running Tests

The project uses Pytest for automated testing.

Run:

```bash
python -m pytest -v
```

### Test Coverage

The implemented tests cover:

- Retrieving tasks
- Adding tasks
- Updating tasks
- Deleting tasks
- Invalid priority validation
- Invalid status validation
- Filtering tasks by status
- Sorting tasks by priority
- Sorting tasks by due date

**Latest test result: 9 tests passed.**

## 💡 Design Decisions

1. **Flask:** Selected because it is lightweight and makes it straightforward to build REST APIs using Python.
2. **SQLite:** Selected because it provides persistent database storage without requiring a separate database server.
3. **REST API Architecture:** Used to separate backend operations from frontend interactions, making the application easier to maintain and extend.

## 🔮 Future Improvements

- Add user authentication and authorization.
- Implement task search functionality.
- Add pagination for large task lists.
- Improve responsive design for mobile devices.
- Add task reminders and notifications.
- Deploy the application online.

## 👨‍💻 Author

**Harshal Alam**

GitHub: [Harshalalam](https://github.com/Harshalalam)

---

If you find this project useful, feel free to explore the repository and its implementation.

