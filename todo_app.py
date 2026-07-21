from flask import Flask, render_template, request, redirect, url_for
import uuid

app = Flask(__name__)

# In-memory task storage
tasks = []


@app.route('/')
def index():
    """Display all tasks, with optional filter."""
    filter_by = request.args.get('filter', 'all')

    if filter_by == 'active':
        filtered_tasks = [t for t in tasks if not t['done']]
    elif filter_by == 'completed':
        filtered_tasks = [t for t in tasks if t['done']]
    else:
        filtered_tasks = tasks
        filter_by = 'all'

    total = len(tasks)
    pending = sum(1 for t in tasks if not t['done'])
    completed_count = sum(1 for t in tasks if t['done'])

    return render_template('index.html', tasks=filtered_tasks,
                           filter_by=filter_by, total=total,
                           pending=pending, completed_count=completed_count)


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
    return redirect(url_for('index', filter=request.args.get('filter', 'all')))


@app.route('/toggle/<task_id>')
def toggle_task(task_id):
    """Toggle task completion status."""
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = not task['done']
            break
    return redirect(url_for('index', filter=request.args.get('filter', 'all')))


@app.route('/delete/<task_id>')
def delete_task(task_id):
    """Delete a task."""
    global tasks
    tasks = [task for task in tasks if task['id'] != task_id]
    return redirect(url_for('index', filter=request.args.get('filter', 'all')))


@app.route('/edit/<task_id>', methods=['POST'])
def edit_task(task_id):
    """Edit a task's title."""
    new_title = request.form.get('title', '').strip()
    if new_title:
        for task in tasks:
            if task['id'] == task_id:
                task['title'] = new_title
                break
    return redirect(url_for('index', filter=request.args.get('filter', 'all')))


@app.route('/clear_completed')
def clear_completed():
    """Delete all completed tasks."""
    global tasks
    tasks = [task for task in tasks if not task['done']]
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)

