import sqlite3

# Database connection
conn = sqlite3.connect("student_records.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    course TEXT NOT NULL,
    semester INTEGER NOT NULL,
    marks REAL NOT NULL
)
""")
sample_students = [
    (101, 'Aarav Sharma', 'Computer Engineering', 6, 85.5),
    (102, 'Priya Patel', 'Information Technology', 6, 91.0),
    (103, 'Rohan Verma', 'Computer Engineering', 5, 78.5),
    (104, 'Sneha Gupta', 'Data Science', 6, 88.0),
    (105, 'Aditya Singh', 'Artificial Intelligence', 5, 92.5),
    (106, 'Neha Joshi', 'Computer Engineering', 4, 81.0),
    (107, 'Rahul Kumar', 'Information Technology', 6, 76.5),
    (108, 'Pooja Mehta', 'Data Science', 5, 89.5),
    (109, 'Vivek Sharma', 'Artificial Intelligence', 4, 84.0),
    (110, 'Anjali Desai', 'Computer Engineering', 6, 95.0)
]

cursor.executemany(
    "INSERT OR IGNORE INTO students VALUES (?, ?, ?, ?, ?)",
    sample_students
)
conn.commit()
conn.commit()

def add_student():
    try:
        roll_no = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        course = input("Enter Course: ")
        semester = int(input("Enter Semester: "))
        marks = float(input("Enter Marks: "))

        cursor.execute("""
        INSERT INTO students VALUES (?, ?, ?, ?, ?)
        """, (roll_no, name, course, semester, marks))

        conn.commit()
        print("Student added successfully!")

    except sqlite3.IntegrityError:
        print("Roll number already exists!")
    except ValueError:
        print("Invalid input!")


def view_students():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if not records:
        print("No student records found.")
    else:
        print("\n--- Student Records ---")
        for student in records:
            print(f"Roll No: {student[0]}")
            print(f"Name: {student[1]}")
            print(f"Course: {student[2]}")
            print(f"Semester: {student[3]}")
            print(f"Marks: {student[4]}")
            print("----------------------")


def search_student():
    roll_no = int(input("Enter Roll No to search: "))
    cursor.execute("SELECT * FROM students WHERE roll_no = ?", (roll_no,))
    student = cursor.fetchone()

    if student:
        print("\nStudent Found")
        print(f"Roll No: {student[0]}")
        print(f"Name: {student[1]}")
        print(f"Course: {student[2]}")
        print(f"Semester: {student[3]}")
        print(f"Marks: {student[4]}")
    else:
        print("Student not found.")


def update_student():
    roll_no = int(input("Enter Roll No to update: "))
    cursor.execute("SELECT * FROM students WHERE roll_no = ?", (roll_no,))
    student = cursor.fetchone()

    if student:
        name = input("Enter New Name: ")
        course = input("Enter New Course: ")
        semester = int(input("Enter New Semester: "))
        marks = float(input("Enter New Marks: "))

        cursor.execute("""
        UPDATE students
        SET name = ?, course = ?, semester = ?, marks = ?
        WHERE roll_no = ?
        """, (name, course, semester, marks, roll_no))

        conn.commit()
        print("Student updated successfully!")
    else:
        print("Student not found.")


def delete_student():
    roll_no = int(input("Enter Roll No to delete: "))
    cursor.execute("SELECT * FROM students WHERE roll_no = ?", (roll_no,))
    student = cursor.fetchone()

    if student:
        cursor.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))
        conn.commit()
        print("Student deleted successfully!")
    else:
        print("Student not found.")


def menu():
    while True:
        print("\n===== Student Record Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank you for using the system!")
            conn.close()
            break
        else:
            print("Invalid choice! Please try again.")


menu()