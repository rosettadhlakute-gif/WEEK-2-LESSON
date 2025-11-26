import json
import os

DATA_FILE = "grades.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

def add_student(data):
    name = input("Enter student name: ").title()
    if name in data:
        print(" Student already exists.")
    else:
        data[name] = []
        print(f" Added student: {name}")
    save_data(data)

def add_grade(data):
    name = input("Enter student name: ").title()
    if name not in data:
        print(" Student not found.")
        return

    try:
        grade = float(input("Enter grade (0–100): "))
        if grade < 0 or grade > 100:
            print(" Invalid grade. Must be between 0 and 100.")
            return
        data[name].append(grade)
        print(f" Added grade {grade} for {name}")
    except ValueError:
        print(" Invalid input, grade must be a number.")
    save_data(data)

def view_students(data):
    print("\n--- STUDENTS ---")
    if not data:
        print("No students added yet.")
    else:
        for student in data:
            print(f"- {student}")

def view_grades(data):
    name = input("Enter student name: ").title()
    if name not in data:
        print(" Student not found.")
        return

    print(f"\nGrades for {name}:")
    grades = data[name]
    if not grades:
        print("No grades available.")
    else:
        print(", ".join(map(str, grades)))

def student_average(data):
    name = input("Enter student name: ").title()
    if name not in data:
        print(" Student not found.")
        return

    grades = data[name]
    if not grades:
        print("No grades available to calculate average.")
        return

    avg = sum(grades) / len(grades)
    print(f"📘 Average for {name}: {avg:.2f}")

def show_menu():
    print("\n--- STUDENT GRADE TRACKER ---")
    print("1. Add Student")
    print("2. Add Grade")
    print("3. View All Students")
    print("4. View Student Grades")
    print("5. View Student Average")
    print("6. Exit")

def main():
    data = load_data()

    while True:
        show_menu()
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_student(data)
        elif choice == "2":
            add_grade(data)
        elif choice == "3":
            view_students(data)
        elif choice == "4":
            view_grades(data)
        elif choice == "5":
            student_average(data)
        elif choice == "6":
            print(" Exiting student grade tracker...")
            break
        else:
            print(" Invalid choice. Try again.")

main()
