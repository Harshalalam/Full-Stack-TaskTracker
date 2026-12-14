
// Get HTML elements
const taskForm = document.getElementById("taskForm");
const taskList = document.getElementById("taskList");
const statusFilter = document.getElementById("statusFilter");
const sortBy = document.getElementById("sortBy");


// FUNCTION 1: GET AND DISPLAY TASKS
async function loadTasks() {

    let url = "/api/tasks";

    const status = statusFilter.value;
    const sort = sortBy.value;

    // Add filter
    if (status) {
        url += "?status=" + status;
    }

    // Add sorting
    if (sort) {
        url += (url.includes("?") ? "&" : "?") + "sort_by=" + sort;
    }

    const response = await fetch(url);
    const tasks = await response.json();

    taskList.innerHTML = "";

    if (tasks.length === 0) {
        taskList.innerHTML = "<p>No tasks found.</p>";
        return;
    }

    tasks.forEach(task => {

        const div = document.createElement("div");
        div.className = "task";

        const title = document.createElement("h3");
        title.textContent = task.title;

        const description = document.createElement("p");
        description.textContent = task.description || "";

        const details = document.createElement("p");
        details.textContent =
            "Priority: " + task.priority +
            " | Due Date: " + (task.dueDate || "Not set");

        const statusSelect = document.createElement("select");

        const statuses = [
            ["todo", "To Do"],
            ["in_progress", "In Progress"],
            ["done", "Completed"]
        ];

        statuses.forEach(item => {
            const option = document.createElement("option");
            option.value = item[0];
            option.textContent = item[1];

            if (task.status === item[0]) {
                option.selected = true;
            }

            statusSelect.appendChild(option);
        });

        // Update status
        statusSelect.addEventListener("change", async function () {
            await updateTask(task.id, {
                status: statusSelect.value
            });
        });

        // Edit button
        const editButton = document.createElement("button");
        editButton.textContent = "Edit";

        editButton.addEventListener("click", function () {
            editTask(task);
        });

        // Delete button
        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";

        deleteButton.addEventListener("click", function () {
            deleteTask(task.id);
        });

        div.appendChild(title);
        div.appendChild(description);
        div.appendChild(details);
        div.appendChild(statusSelect);
        div.appendChild(editButton);
        div.appendChild(deleteButton);

        taskList.appendChild(div);

    });
}


// FUNCTION 2: ADD TASK
taskForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    const task = {
        title: document.getElementById("title").value,
        description: document.getElementById("description").value,
        priority: document.getElementById("priority").value,
        dueDate: document.getElementById("dueDate").value || null
    };

    const response = await fetch("/api/tasks", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(task)
    });

    const result = await response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }

    alert("Task added successfully!");

    taskForm.reset();

    loadTasks();
});


// FUNCTION 3: UPDATE TASK
async function updateTask(id, data) {

    const response = await fetch("/api/tasks/" + id, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }

    loadTasks();
}


// FUNCTION 4: EDIT TASK
async function editTask(task) {

    const newTitle = prompt("Enter new task title:", task.title);

    if (newTitle === null) {
        return;
    }

    if (!newTitle.trim()) {
        alert("Title cannot be empty.");
        return;
    }

    const newDescription = prompt(
        "Enter new description:",
        task.description || ""
    );

    if (newDescription === null) {
        return;
    }

    await updateTask(task.id, {
        title: newTitle,
        description: newDescription
    });
}


// FUNCTION 5: DELETE TASK
async function deleteTask(id) {

    const confirmDelete = confirm(
        "Are you sure you want to delete this task?"
    );

    if (!confirmDelete) {
        return;
    }

    const response = await fetch("/api/tasks/" + id, {
        method: "DELETE"
    });

    const result = await response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }

    alert("Task deleted successfully!");

    loadTasks();
}


// FUNCTION 6: FILTER TASKS
statusFilter.addEventListener("change", loadTasks);


// FUNCTION 7: SORT TASKS
sortBy.addEventListener("change", loadTasks);


// LOAD TASKS WHEN WEBSITE OPENS
loadTasks();
