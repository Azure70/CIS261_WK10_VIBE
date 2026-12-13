#Azure
#CIS261
#WK10 VIBE Coding

import os


class Student:
    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name
        self.student_id = student_id
        self.test1 = float(test1)
        self.test2 = float(test2)
        self.test3 = float(test3)
        self.average = self.calculate_average()
        self.grade = self.calculate_grade()

    def calculate_average(self):
        return (self.test1 + self.test2 + self.test3) / 3

    def calculate_grade(self):
        if self.average >= 90:
            return "A"
        elif self.average >= 80:
            return "B"
        elif self.average >= 70:
            return "C"
        elif self.average >= 60:
            return "D"
        else:
            return "F"

    def to_file_string(self):
        return (f"{self.name}|{self.student_id}|"
                f"{self.test1:.2f}|{self.test2:.2f}|{self.test3:.2f}|"
                f"{self.average:.2f}|{self.grade}")


def load_students(filename):
    students = []

    try:
        if os.path.exists(filename):
            with open(filename, "r") as file:
                for line in file:
                    line = line.strip()
                    if line:
                        parts = line.split("|")

                        if len(parts) >= 7:
                            name = parts[0]
                            student_id = parts[1]
                            test1 = float(parts[2])
                            test2 = float(parts[3])
                            test3 = float(parts[4])

                            students.append(
                                Student(name, student_id, test1, test2, test3)
                            )

            print(f"\nLoaded {len(students)} student(s) from file.")

    except Exception as e:
        print(f"Error loading file: {e}")

    return students


def save_students(filename, students):
    try:
        with open(filename, "w") as file:
            for student in students:
                file.write(student.to_file_string() + "\n")

        print("\nStudent records saved successfully.")

    except Exception as e:
        print(f"Error saving file: {e}")


def get_score(test_name):
    while True:
        try:
            score = float(input(f"Enter {test_name} score: "))

            if 0 <= score <= 100:
                return score
            else:
                print("Score must be between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def add_student(students):
    print("\n--- Add Student ---")

    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    test1 = get_score("Test 1")
    test2 = get_score("Test 2")
    test3 = get_score("Test 3")

    student = Student(name, student_id, test1, test2, test3)
    students.append(student)

    print("\nStudent added successfully!")
    print(f"Average: {student.average:.2f}")
    print(f"Grade: {student.grade}")


def display_students(students):
    print("\n--- Student Records ---")

    if not students:
        print("No student records found.")
        return

    print("-" * 90)
    print(
        f"{'Name':<20}"
        f"{'ID':<15}"
        f"{'Test1':<10}"
        f"{'Test2':<10}"
        f"{'Test3':<10}"
        f"{'Average':<10}"
        f"{'Grade':<10}"
    )
    print("-" * 90)

    for student in students:
        print(
            f"{student.name:<20}"
            f"{student.student_id:<15}"
            f"{student.test1:<10.2f}"
            f"{student.test2:<10.2f}"
            f"{student.test3:<10.2f}"
            f"{student.average:<10.2f}"
            f"{student.grade:<10}"
        )

    print("-" * 90)
    print(f"Total Students: {len(students)}")


def display_statistics(students):
    print("\n--- Class Statistics ---")

    if not students:
        print("No student records available.")
        return

    averages = [student.average for student in students]

    highest = max(averages)
    lowest = min(averages)
    class_average = sum(averages) / len(averages)

    print(f"Highest Average : {highest:.2f}")
    print(f"Lowest Average  : {lowest:.2f}")
    print(f"Class Average   : {class_average:.2f}")


def search_student(students):
    print("\n--- Search Student ---")

    if not students:
        print("No student records available.")
        return

    search_name = input("Enter student name to search: ").strip().lower()

    found = False

    for student in students:
        if search_name in student.name.lower():
            if not found:
                print("\nSearch Results:")
                print("-" * 70)

            found = True

            print(
                f"Name: {student.name}, "
                f"ID: {student.student_id}, "
                f"Average: {student.average:.2f}, "
                f"Grade: {student.grade}"
            )

    if not found:
        print("Student not found.")


def display_menu():
    print("\n" + "=" * 40)
    print("STUDENT GRADE CALCULATOR")
    print("=" * 40)
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Class Statistics")
    print("4. Search Student")
    print("5. Save Records")
    print("ESC. Exit Program")
    print("=" * 40)


def main():
    filename = "student_grades.txt"

    students = load_students(filename)

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip().upper()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            display_statistics(students)

        elif choice == "4":
            search_student(students)

        elif choice == "5":
            save_students(filename, students)

        elif choice == "ESC":
            save_students(filename, students)
            print("\nProgram closed. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()