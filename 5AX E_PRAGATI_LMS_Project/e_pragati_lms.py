import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("lms.db")
cursor = conn.cursor()

# Create tables
cursor.execute('''CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    password TEXT
)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS courses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT,
    description TEXT
)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS enrollments(
    student_id INTEGER,
    course_id INTEGER,
    FOREIGN KEY(student_id) REFERENCES students(id),
    FOREIGN KEY(course_id) REFERENCES courses(id)
)''')

def register_student():
    name = input("Enter Name: ")
    email = input("Enter Email: ")
    password = input("Enter Password: ")
    cursor.execute("INSERT INTO students (name, email, password) VALUES (?, ?, ?)", (name, email, password))
    conn.commit()
    print("✅ Student registered successfully!")

def add_course():
    course_name = input("Enter Course Name: ")
    description = input("Enter Description: ")
    cursor.execute("INSERT INTO courses (course_name, description) VALUES (?, ?)", (course_name, description))
    conn.commit()
    print("✅ Course added successfully!")

def enroll_student():
    student_id = input("Enter Student ID: ")
    course_id = input("Enter Course ID: ")
    cursor.execute("INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)", (student_id, course_id))
    conn.commit()
    print("✅ Student enrolled successfully!")

def view_courses():
    cursor.execute("SELECT * FROM courses")
    for row in cursor.fetchall():
        print(row)

def main():
    while True:
        print("\n===== E-PRAGATI LMS MANAGEMENT SYSTEM =====")
        print("1. Register Student")
        print("2. Add Course")
        print("3. Enroll Student")
        print("4. View Courses")
        print("5. Exit")

        choice = input("Enter your choice: ")
        if choice == '1':
            register_student()
        elif choice == '2':
            add_course()
        elif choice == '3':
            enroll_student()
        elif choice == '4':
            view_courses()
        elif choice == '5':
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
