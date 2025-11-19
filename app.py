from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

TASKS_FILE = "tasks.json"



def load_tasks():
    """Lire les tâches depuis tasks.json"""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    """Écrire les tâches dans tasks.json"""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


@app.route('/')
def home():
    tasks = load_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    tasks = load_tasks()
    title = request.form.get("title")
    priority = request.form.get("priority")   

    if title:
        new_id = max([task["id"] for task in tasks], default=0) + 1
        tasks.append({
            "id": new_id,
            "title": title,
            "done": False,
            "priority": priority
        })
        save_tasks(tasks)  

    return redirect(url_for("home"))

@app.route("/edit/<int:task_id>")
def edit_task(task_id):
    tasks = load_tasks()
    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        return "Tâche introuvable", 404
    return render_template("edit.html", task=task)

@app.route("/update/<int:task_id>", methods=["POST"])
def update_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = request.form.get("title")
            task["priority"] = request.form.get("priority")
            break
    save_tasks(tasks)  
    return redirect(url_for("home"))

@app.route("/done/<int:task_id>")
def mark_done(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            break
    save_tasks(tasks)  
    return redirect(url_for("home"))

@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    tasks = load_tasks()
    tasks = [task for task in tasks if task["id"] != task_id]
    save_tasks(tasks)  
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
