
from flask import Blueprint, render_template, request, redirect, url_for, flash

from database.database import (
    add_student,
    get_students,
    search_student,
    update_student,
    delete_student,
    get_student_by_id
)

main = Blueprint("main", __name__)


# Dashboard
@main.route("/")
def home():
    students = get_students()

    return render_template(
        "index.html",
        students=students,
        total_students=len(students),
        search_name=""
    )


# Add Student
@main.route("/add", methods=["POST"])
def add_enquiry():

    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    course = request.form.get("course", "").strip()

    if not name or not phone or not course:
        flash("Please fill all fields.", "error")

    elif not phone.isdigit() or len(phone) != 10:
        flash("Phone number must contain exactly 10 digits.", "error")

    else:
        add_student(name, phone, course)
        flash("Student added successfully!", "success")

    return redirect(url_for("main.home"))


# Search Student
@main.route("/search")
def search_enquiry():

    name = request.args.get("name", "").strip()

    if not name:
        flash("Please enter a student name.", "error")
        return redirect(url_for("main.home"))

    students = search_student(name)

    if not students:
        flash("No matching student found.", "error")

    return render_template(
        "index.html",
        students=students,
        total_students=len(get_students()),
        search_name=name
    )


# Update Student
@main.route("/update", methods=["POST"])
def update_enquiry():

    student_id = request.form.get("student_id", "").strip()
    new_course = request.form.get("course", "").strip()

    if not student_id.isdigit() or not new_course:
        flash("Please enter valid Student ID and Course.", "error")

    else:
        updated = update_student(int(student_id), new_course)

        if updated:
            flash("Student course updated successfully!", "success")
        else:
            flash("Student not found.", "error")

    return redirect(url_for("main.home"))


# Delete Student
@main.route("/delete", methods=["POST"])
def delete_enquiry():

    student_id = request.form.get("student_id", "").strip()

    if not student_id.isdigit():
        flash("Please enter a valid Student ID.", "error")

    else:
        deleted = delete_student(int(student_id))

        if deleted:
            flash("Student deleted successfully!", "success")
        else:
            flash("Student not found.", "error")

    return redirect(url_for("main.home"))


# Student Details
@main.route("/student/<int:student_id>")
def student_details(student_id):

    student = get_student_by_id(student_id)

    if student is None:
        return "Student not found", 404

    return render_template(
        "student_details.html",
        student=student
    )
