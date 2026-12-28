import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "students.db"


def connect():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def run(query, params=()):
    """Run a query that changes data and return the number of affected rows."""
    connection = connect()
    with connection:
        count = connection.execute(query, params).rowcount
    connection.close()
    return count


def fetch(query, params=()):
    """Run a SELECT query and return all rows."""
    connection = connect()
    rows = connection.execute(query, params).fetchall()
    connection.close()
    return rows


def create_table():
    run("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL CHECK (age BETWEEN 16 AND 80),
            department TEXT NOT NULL,
            grade REAL NOT NULL CHECK (grade BETWEEN 0 AND 100)
        )
    """)


def add_student(name, age, department, grade):
    run(
        "INSERT INTO students (name, age, department, grade) VALUES (?, ?, ?, ?)",
        (name, age, department, grade),
    )


def get_students():
    return fetch("SELECT * FROM students ORDER BY id")


def search_students(name):
    return fetch("SELECT * FROM students WHERE name LIKE ?", (f"%{name}%",))


def update_grade(student_id, grade):
    return run("UPDATE students SET grade = ? WHERE id = ?", (grade, student_id))


def delete_student(student_id):
    return run("DELETE FROM students WHERE id = ?", (student_id,))


def department_report():
    return fetch("""
        SELECT department, COUNT(*) AS total, ROUND(AVG(grade), 1) AS average
        FROM students
        GROUP BY department
        ORDER BY average DESC
    """)