# Store student records
students = []


# Function to calculate grade
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Function to add Students Data
def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Error: Student name cannot be empty.")
        return

    try:
        mark = float(input("Enter student mark (0-100): "))

        if mark < 0 or mark > 100:
            print("Error: Marks must be between 0 and 100.")
            return

        grade = get_grade(mark)

        student = {
            "name": name,
            "mark": mark,
            "grade": grade
        }

        students.append(student)

        print(f"Student {name} added successfully!")

    except ValueError:
        print("Invalid input! Please enter a numeric mark.")


# Function to display results
def show_results():

    if not students:
        print("\nNo student records available.")
        return

    print("\n" + "=" * 40)
    print("           STUDENT RESULTS")
    print("=" * 40)

    print(f"{'Name':<15}{'Mark':<12}{'Grade':<10}")
    print("-" * 40)

    for student in students:
        print(
            f"{student['name']:<15}"
            f"{student['mark']:<12.1f}"
            f"{student['grade']:<10}"
        )

    # Calculate statistics
    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("-" * 40)
    print(f"Average : {average:.1f}")
    print(f"Highest : {highest:.1f}")
    print(f"Lowest  : {lowest:.1f}")
    print("=" * 40)

while True:

    print("\n===== STUDENT GRADE MANAGER =====")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Quit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        show_results()

    elif choice == "3":
        print("Thank you for using Student Grade Manager!")
        break

    else:
        print("Invalid choice! Please select 1, 2, or 3.")