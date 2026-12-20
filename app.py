
# ClassPilot - Coaching Institute Management System

from database.database import (
    create_table,
    add_student,
    get_students,
    search_student,
    update_student,
    delete_student
)


# Welcome function
def welcome():
    print("\n================================")
    print("       WELCOME TO CLASSPILOT")
    print("================================")
    print("Coaching Institute Management System")


# Add new enquiry
def add_enquiry():
    print("\n------ ADD NEW ENQUIRY ------")

    name = input("Enter student name: ").strip()
    phone = input("Enter phone number: ").strip()
    course = input("Enter course name: ").strip()

    if not name or not phone or not course:
        print("All fields are required.")
        return

    add_student(name, phone, course)
    print("\nStudent enquiry saved successfully!")


# View all enquiries
def view_enquiries():
    print("\n------ ALL STUDENT ENQUIRIES ------")

    students = get_students()

    if len(students) == 0:
        print("No enquiries available.")
        return

    for student in students:
        print("\nID:", student[0])
        print("Name:", student[1])
        print("Phone:", student[2])
        print("Course:", student[3])
        print("------------------------")


# Search student
def search_enquiry():
    print("\n------ SEARCH STUDENT ------")

    name = input("Enter student name: ").strip()

    if not name:
        print("Please enter a student name.")
        return

    students = search_student(name)

    if len(students) == 0:
        print("Student not found.")
        return

    for student in students:
        print("\nStudent Found!")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Phone:", student[2])
        print("Course:", student[3])
        print("------------------------")


# Update student course
def update_enquiry():
    print("\n------ UPDATE STUDENT COURSE ------")

    student_id = input("Enter student ID: ").strip()

    if not student_id.isdigit():
        print("Please enter a valid student ID.")
        return

    new_course = input("Enter new course name: ").strip()

    if not new_course:
        print("Course name cannot be empty.")
        return

    result = update_student(int(student_id), new_course)

    if result > 0:
        print("\nStudent course updated successfully!")
    else:
        print("\nStudent ID not found.")


# Delete student
def delete_enquiry():
    print("\n------ DELETE STUDENT ------")

    student_id = input("Enter student ID: ").strip()

    if not student_id.isdigit():
        print("Please enter a valid student ID.")
        return

    confirm = input(
        "Are you sure you want to delete this student? (yes/no): "
    ).strip().lower()

    if confirm == "yes":
        result = delete_student(int(student_id))

        if result > 0:
            print("\nStudent deleted successfully!")
        else:
            print("\nStudent ID not found.")
    else:
        print("\nDelete cancelled.")


# Main menu
def main():
    create_table()
    welcome()

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Add New Enquiry")
        print("2. View All Enquiries")
        print("3. Search Student")
        print("4. Update Student Course")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_enquiry()

        elif choice == "2":
            view_enquiries()

        elif choice == "3":
            search_enquiry()

        elif choice == "4":
            update_enquiry()

        elif choice == "5":
            delete_enquiry()

        elif choice == "6":
            print("\nThank you for using ClassPilot!")
            break

        else:
            print("\nInvalid choice. Please try again.")


# Start application
if __name__ == "__main__":
    main()
