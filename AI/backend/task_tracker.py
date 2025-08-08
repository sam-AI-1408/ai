import json
import os

TASK_FILE = 'data/tasks.json'

def load_tasks(username):
    if not os.path.exists(TASK_FILE):
        return []
    with open(TASK_FILE, 'r') as f:
        data = json.load(f)
    return data.get(username, [])

def save_tasks(username, tasks):
    if not os.path.exists(TASK_FILE):
        with open(TASK_FILE, 'w') as f:
            json.dump({}, f)

    with open(TASK_FILE, 'r') as f:
        data = json.load(f)

    data[username] = tasks

    with open(TASK_FILE, 'w') as f:
        json.dump(data, f, indent=2)
import sqlite3

def get_tasks(username):
    conn = sqlite3.connect('sam_ai.db')
    c = conn.cursor()
    c.execute("SELECT title, status FROM tasks WHERE username = ?", (username,))
    tasks = c.fetchall()
    conn.close()
    return tasks
def add_task(username, title, description):
    tasks = load_tasks(username)
    task = {"title": title, "description": description, "completed": False}
    tasks.append(task)
    save_tasks(username, tasks)
    # backend/task_tracker.py

