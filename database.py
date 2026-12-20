
import sqlite3


# Database Connection
def get_connection():
    return sqlite3.connect("database/classpilot.db")


# Create Database Table
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS enquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Add Student
def add_student(name, phone, course):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO enquiries (name, phone, course) VALUES (?, ?, ?)",
        (name, phone, course)
    )

    conn.commit()
    conn.close()


# Get All Students
def get_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM enquiries")
    students = cursor.fetchall()

    conn.close()
    return students


# Search Student
def search_student(name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM enquiries WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    students = cursor.fetchall()

    conn.close()
    return students


# Get One Student By ID
def get_student_by_id(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM enquiries WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    conn.close()
    return student


# Update Student Course
def update_student(student_id, new_course):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE enquiries SET course = ? WHERE id = ?",
        (new_course, student_id)
    )

    conn.commit()
    updated = cursor.rowcount > 0

    conn.close()
    return updated


# Delete Student
def delete_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM enquiries WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    deleted = cursor.rowcount > 0

    conn.close()
    return deleted


# Create Table When Module Loads
create_table()
