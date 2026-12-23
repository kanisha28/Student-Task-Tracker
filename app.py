
from flask import Flask, request, redirect, render_template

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

    # Filter tasks
    filtered_tasks = [
        (i, task) for i, task in enumerate(tasks)
        if search in task["name"].lower()
    ]

    return render_template(
        "index.html",
        tasks=filtered_tasks,
        total=total,
        pending=pending,
        completed=completed,
        search=request.args.get("search", "")
    )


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
