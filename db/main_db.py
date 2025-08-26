import sqlite3
from db import queries
from config import db_path


def init_db():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.CREATE_TASKS)
    # cursor.execute(queries.TEST_CREATE)
    print('База данных подключена!')
    conn.commit()
    conn.close()


def add_task(task):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.INSERT_TASK, (task,))
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return task_id


def get_task(filter_type='all', sort_by=None, sort_order='asc'):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    base_query = ""
    if filter_type == 'completed':
        base_query = "SELECT id, task, completed, created_at FROM tasks WHERE completed = 1"
    elif filter_type == 'uncompleted':
        base_query = "SELECT id, task, completed, created_at FROM tasks WHERE completed = 0"
    else:
        base_query = "SELECT id, task, completed, created_at FROM tasks"

  
    if sort_by == 'date':
        base_query += f" ORDER BY datetime(created_at) {sort_order.upper()}"
    elif sort_by == 'status':
        base_query += f" ORDER BY completed {sort_order.upper()}"

    cursor.execute(base_query)
    tasks = cursor.fetchall()
    conn.close()
    return tasks


def delete_task(task_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_TASK, (task_id,))
    conn.commit()
    conn.close()


def update_task(task_id, new_task=None, completed=None):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    if new_task is not None:
        cursor.execute(queries.UPDATE_TASK, (new_task, task_id))
    
    if completed is not None:
        cursor.execute("UPDATE tasks SET completed = ? WHERE id = ?", (completed, task_id))

    conn.commit()
    conn.close()
