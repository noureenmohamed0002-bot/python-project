from flask import Flask, render_template, request, redirect, url_for
import uuid

app = Flask(__name__)

# In-memory task storage
tasks = []


@app.route('/')
def index():
    """Display all tasks."""
    return render_template('index.html', tasks=tasks)


@app.route('/add', methods=['POST'])
def add_task():
    """Add a new task."""
    title = request.form.get('title', '').strip()
    if title:
        task = {
            'id': str(uuid.uuid4()),
            'title': title,
            'done': False
        }
        tasks.append(task)
    return redirect(url_for('index'))


@app.route('/toggle/<task_id>')
def toggle_task(task_id):
    """Toggle task completion status."""
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = not task['done']
            break
    return redirect(url_for('index'))


@app.route('/delete/<task_id>')
def delete_task(task_id):
    """Delete a task."""
    global tasks
    tasks = [task for task in tasks if task['id'] != task_id]
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)

