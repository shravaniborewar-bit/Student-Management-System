import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")

# Add student
def add_student():
    name = input("Enter Student Name: ").strip()
    age = int(input("Enter Student Age: "))
    course = input("Enter Course: ").strip()

    cursor.execute(
        "INSERT INTO students(name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )

    conn.commit()
    print("\nStudent added successfully!")

# View students
def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if not students:
        print("\nNo records found.")
    else:
        print("\n----- STUDENT RECORDS -----")
        for student in students:
            print(f"ID: {student[0]}")
            print(f"Name: {student[1]}")
            print(f"Age: {student[2]}")
            print(f"Course: {student[3]}")
            print("-------------------------")

# Search student
def search_student():
    name = input("Enter student name to search: ").strip()
    cursor.execute("SELECT * FROM students")
    print(cursor.fetchall())

    cursor.execute(
    "SELECT * FROM students WHERE TRIM(LOWER(name)) = TRIM(LOWER(?))",
    (name,)
)

    student = cursor.fetchone()

    if student:
        print("\nStudent Found!")
        print(f"ID: {student[0]}")
        print(f"Name: {student[1]}")
        print(f"Age: {student[2]}")
        print(f"Course: {student[3]}")
    else:
        print("\nStudent not found.")

# Update student
def update_student():
    student_id = int(input("Enter Student ID to update: "))

    cursor.execute(
        "SELECT * FROM students WHERE id=?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        new_name = input("Enter new name: ")
        new_age = int(input("Enter new age: "))
        new_course = input("Enter new course: ")

        cursor.execute(
            """
            UPDATE students
            SET name=?, age=?, course=?
            WHERE id=?
            """,
            (new_name, new_age, new_course, student_id)
        )

        conn.commit()
        print("\nStudent updated successfully!")

    else:
        print("\nStudent not found.")

# Delete student
def delete_student():
    student_id = int(input("Enter Student ID to delete: "))

    cursor.execute(
        "SELECT * FROM students WHERE id=?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        cursor.execute(
            "DELETE FROM students WHERE id=?",
            (student_id,)
        )

        conn.commit()
        print("\nStudent deleted successfully!")

    else:
        print("\nStudent not found.")

# Menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        view_students()

    elif choice == 3:
        search_student()

    elif choice == 4:
        update_student()

    elif choice == 5:
        delete_student()

    elif choice == 6:
        print("\nThank you for using Student Management System!")
        break

    else:
        print("\nInvalid choice")

conn.close()