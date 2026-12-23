
from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)

tasks = []


@app.route("/", methods=["GET", "POST"])
def home():

    # Add a new task
    if request.method == "POST":
        task = request.form.get("task", "").strip()
        priority = request.form.get("priority", "Medium")

        if priority not in ["High", "Medium", "Low"]:
            priority = "Medium"

        if task:
            tasks.append({
                "name": task,
                "completed": False,
                "priority": priority
            })

        return redirect("/")

    # Search tasks
    search = request.args.get("search", "").strip().lower()

    # Dashboard statistics
    total = len(tasks)
    completed = sum(1 for task in tasks if task["completed"])
    pending = total - completed

    items = ""
    matching_tasks = 0

    # Display tasks
    for i, task in enumerate(tasks):

        if search and search not in task["name"].lower():
            continue

        matching_tasks += 1

        status = "Completed" if task["completed"] else "Pending"
        css = "completed" if task["completed"] else "pending"
        priority = task.get("priority", "Medium").lower()

        action = (
            '<span class="done-label">✓ Completed</span>'
            if task["completed"]
            else f'<a class="complete-btn" href="/complete/{i}">✓ Complete</a>'
        )

        items += f"""
        <div class="task-card">

            <div class="task-info">
                <span class="task-dot {css}"></span>

                <div>
                    <h3 class="{css}">{escape(task['name'])}</h3>
                    <small>{status}</small>
                    <br>

                    <span class="priority {priority}">
                        {escape(task.get("priority", "Medium"))} Priority
                    </span>
                </div>
            </div>

            <div class="actions">
                {action}
                <a class="delete-btn" href="/delete/{i}">Delete</a>
            </div>

        </div>
        """

    # Empty task and search results messages
    if total == 0:
        items = """
        <div class="empty">
            <div class="empty-icon">📝</div>
            <h3>No tasks yet!</h3>
            <p>Add your first task and start being productive.</p>
        </div>
        """

    elif matching_tasks == 0:
        items = """
        <div class="empty">
            <div class="empty-icon">🔍</div>
            <h3>No matching tasks found!</h3>
            <p>Try searching with another task name.</p>
        </div>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Task Tracker</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">

        <style>

            * {{
                box-sizing: border-box;
            }}

            body {{
                margin: 0;
                font-family: Arial, sans-serif;
                background: #f4f3fb;
                color: #24213b;
            }}

            header {{
                background: linear-gradient(120deg, #6254d9, #9475ee);
                color: white;
                padding: 35px 20px 65px;
            }}

            .header-content {{
                max-width: 850px;
                margin: auto;
            }}

            header h1 {{
                font-size: 30px;
                margin: 0 0 10px;
            }}

            header p {{
                margin: 0;
                opacity: .9;
            }}

            .container {{
                max-width: 850px;
                margin: -35px auto 40px;
                padding: 0 18px;
            }}

            .stats {{
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 15px;
                margin-bottom: 25px;
            }}

            .stat {{
                background: white;
                padding: 22px;
                border-radius: 15px;
                box-shadow: 0 5px 20px #25204b0c;
            }}

            .stat h2 {{
                margin: 0 0 8px;
                font-size: 27px;
                color: #6655d9;
            }}

            .stat p {{
                margin: 0;
                color: #77738b;
                font-size: 13px;
            }}

            .panel {{
                background: white;
                padding: 28px;
                border-radius: 18px;
                box-shadow: 0 5px 25px #25204b0c;
            }}

            .panel h2 {{
                margin-top: 0;
            }}

            form {{
                display: flex;
                gap: 10px;
                margin: 20px 0 30px;
            }}

            input, select {{
                padding: 15px;
                border: 1px solid #dedbea;
                border-radius: 10px;
                font-size: 14px;
                outline: none;
            }}

            input {{
                flex: 1;
                min-width: 0;
            }}

            select {{
                background: white;
                color: #39344f;
            }}

            input:focus, select:focus {{
                border-color: #7967e5;
            }}

            button {{
                border: none;
                background: #6959dc;
                color: white;
                padding: 0 22px;
                border-radius: 10px;
                font-size: 14px;
                font-weight: bold;
                cursor: pointer;
            }}

            button:hover {{
                background: #5142c1;
            }}

            .search-form {{
                margin-bottom: 25px;
            }}

            .search-form a {{
                text-decoration: none;
                padding: 13px;
                border-radius: 10px;
                font-size: 13px;
            }}

            .task-card {{
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 15px;
                padding: 17px;
                margin-top: 12px;
                border: 1px solid #eeeaf6;
                border-radius: 12px;
            }}

            .task-info {{
                display: flex;
                align-items: center;
                gap: 12px;
                min-width: 0;
            }}

            .task-info h3 {{
                font-size: 15px;
                margin: 0 0 6px;
                overflow-wrap: anywhere;
            }}

            .task-info small {{
                color: #89869a;
            }}

            .task-dot {{
                width: 11px;
                height: 11px;
                border-radius: 50%;
                flex-shrink: 0;
            }}

            .pending {{
                color: #dc9630;
            }}

            .completed {{
                color: #269d72;
            }}

            .task-dot.pending {{
                background: #e9a43c;
            }}

            .task-dot.completed {{
                background: #269d72;
            }}

            .priority {{
                display: inline-block;
                margin-top: 7px;
                padding: 5px 9px;
                border-radius: 20px;
                font-size: 11px;
                font-weight: bold;
            }}

            .priority.high {{
                background: #ffe4e5;
                color: #d43f50;
            }}

            .priority.medium {{
                background: #fff1d8;
                color: #b77916;
            }}

            .priority.low {{
                background: #e1f7eb;
                color: #21865e;
            }}

            .actions {{
                display: flex;
                gap: 8px;
                align-items: center;
                flex-shrink: 0;
            }}

            .actions a {{
                text-decoration: none;
                font-size: 12px;
                padding: 9px 11px;
                border-radius: 8px;
            }}

            .complete-btn {{
                color: #21865e;
                background: #e8f8f0;
            }}

            .done-label {{
                color: #21865e;
                font-size: 12px;
            }}

            .delete-btn {{
                color: #d44d5c;
                background: #fff0f1;
            }}

            .empty {{
                text-align: center;
                padding: 35px 10px;
                color: #89869a;
            }}

            .empty-icon {{
                font-size: 40px;
            }}

            .empty h3 {{
                color: #39344f;
            }}

            footer {{
                text-align: center;
                color: #9893aa;
                font-size: 12px;
                padding: 20px;
            }}

            @media(max-width: 550px) {{

                .stats {{
                    gap: 8px;
                }}

                .stat {{
                    padding: 14px 9px;
                }}

                .stat h2 {{
                    font-size: 22px;
                }}

                .stat p {{
                    font-size: 11px;
                }}

                .panel {{
                    padding: 18px;
                }}

                form {{
                    flex-direction: column;
                }}

                button {{
                    padding: 14px;
                }}

                .task-card {{
                    align-items: flex-start;
                    flex-direction: column;
                }}

            }}

        </style>
    </head>

    <body>

        <header>
            <div class="header-content">
                <h1>🎓 Student Task Tracker</h1>
                <p>Organize your studies. Manage your tasks. Achieve your goals.</p>
            </div>
        </header>

        <div class="container">

            <div class="stats">

                <div class="stat">
                    <h2>{total}</h2>
                    <p>Total Tasks</p>
                </div>

                <div class="stat">
                    <h2>{pending}</h2>
                    <p>Pending Tasks</p>
                </div>

                <div class="stat">
                    <h2>{completed}</h2>
                    <p>Completed Tasks</p>
                </div>

            </div>

            <div class="panel">

                <h2>My Tasks 📝</h2>

                <p style="color:#89869a;font-size:14px">
                    What would you like to accomplish today?
                </p>

                <!-- Add Task Form -->
                <form method="POST">

                    <input
                        type="text"
                        name="task"
                        placeholder="Enter your task..."
                        required
                    >

                    <select name="priority">
                        <option value="High">High Priority</option>
                        <option value="Medium" selected>Medium Priority</option>
                        <option value="Low">Low Priority</option>
                    </select>

                    <button type="submit">+ Add Task</button>

                </form>

                <!-- Search Task Form -->
                <form method="GET" class="search-form">

                    <input
                        type="text"
                        name="search"
                        placeholder="🔍 Search your tasks..."
                        value="{escape(request.args.get('search', ''))}"
                    >

                    <button type="submit">Search</button>

                    <a href="/" class="delete-btn">Clear</a>

                </form>

                {items}

            </div>
        </div>

        <footer>
            Student Task Tracker | Stay organized and productive 💜
        </footer>

    </body>
    </html>
    """


@app.route("/complete/<int:index>")
def complete(index):

    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True

    return redirect("/")


@app.route("/delete/<int:index>")
def delete(index):

    if 0 <= index < len(tasks):
        tasks.pop(index)

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
