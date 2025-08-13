from flask import Flask, render_template, request, redirect, url_for, jsonify
from models import TodoList, Task
from datetime import datetime
import json
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-here')

# Initialize in-memory storage (you can replace with a database)
todo_lists = {}
task_counter = 1

@app.route('/')
def index():
    return render_template('index.html', todo_lists=todo_lists)

@app.route('/create_list', methods=['POST'])
def create_list():
    list_name = request.form.get('list_name')
    if list_name and list_name not in todo_lists:
        todo_lists[list_name] = TodoList(list_name)
    return redirect(url_for('index'))

@app.route('/add_task/<list_name>', methods=['POST'])
def add_task(list_name):
    global task_counter
    task_description = request.form.get('task_description')
    priority = request.form.get('priority', 'medium')
    due_date = request.form.get('due_date')
    
    if list_name in todo_lists and task_description:
        task = Task(
            id=task_counter,
            description=task_description,
            priority=priority,
            due_date=due_date
        )
        todo_lists[list_name].add_task(task)
        task_counter += 1
    
    return redirect(url_for('index'))

@app.route('/toggle_task/<list_name>/<int:task_id>')
def toggle_task(list_name, task_id):
    if list_name in todo_lists:
        todo_lists[list_name].toggle_task(task_id)
    return redirect(url_for('index'))

@app.route('/delete_task/<list_name>/<int:task_id>')
def delete_task(list_name, task_id):
    if list_name in todo_lists:
        todo_lists[list_name].remove_task(task_id)
    return redirect(url_for('index'))

@app.route('/delete_list/<list_name>')
def delete_list(list_name):
    if list_name in todo_lists:
        del todo_lists[list_name]
    return redirect(url_for('index'))

@app.route('/api/tasks/<list_name>')
def get_tasks_api(list_name):
    if list_name in todo_lists:
        tasks = [task.__dict__ for task in todo_lists[list_name].tasks]
        return jsonify(tasks)
    return jsonify([])

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
