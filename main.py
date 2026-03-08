import sqlite3

# Database connection
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
age INTEGER,
course TEXT
)
""")

conn.commit()

# Function
def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter age: "))
    course = input("Enter course: ")

    cursor.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )
    conn.commit()

    print("Student added successfully!")
    
def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    for student in students:
        print(student)
        
def delete_student():
    student_id = int(input("Enter student ID to delete: "))

    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()

    print("Student deleted successfully!")

while True:

    print("\n1 Add Student")
    print("2 View Students")
    print("3 Delete Student")
    print("4 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        delete_student()

    elif choice == "4":
        break

    else:
        print("Invalid choice")

