# ==================================================
# Student Grade Calculator
# Week 2 Project - Control Flow & Data Structures
# Created by: Bhoomika M N
# ==================================================

# ANSI color codes
GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"


# ------------------------------------------
# Function to calculate grade
# ------------------------------------------
def calculate_grade(avg):

    if avg >= 90:
        return "A", "Excellent! Keep up the great work!"
    elif avg >= 80:
        return "B", "Very Good! You're doing well."
    elif avg >= 70:
        return "C", "Good. Room for improvement."
    elif avg >= 60:
        return "D", "Needs Improvement. Please study more."
    else:
        return "F", "Failed. Please seek help from teacher."


# ------------------------------------------
# Function for grade colors
# ------------------------------------------
def grade_color(grade):

    if grade == "A":
        return GREEN
    elif grade == "B":
        return BLUE
    elif grade == "C":
        return YELLOW
    else:
        return RED


# ------------------------------------------
# Function to validate marks
# ------------------------------------------
def get_valid_marks(subject):

    while True:
        try:
            marks = float(input(f"Enter {subject} marks (0-100): "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100!")

        except ValueError:
            print("Invalid input! Please enter numbers only.")


# ------------------------------------------
# Function to display all student results
# ------------------------------------------
def display_results(results):

    if len(results) == 0:
        print("No student records found!")
        return

    print("\n" + "=" * 80)
    print("                     STUDENT RESULTS")
    print("=" * 80)

    print(f"{'Name':<20} {'Average':<10} {'Grade':<10} {'Comment'}")
    print("-" * 80)

    for student in results:

        color = grade_color(student["grade"])

        print(
            f"{student['name']:<20} "
            f"{student['average']:<10.2f} "
            f"{color}{student['grade']:<10}{RESET} "
            f"{student['comment']}"
        )

    print("=" * 80)


# ------------------------------------------
# Function to display class statistics
# ------------------------------------------
def display_statistics(results):

    if len(results) == 0:
        print("No data available!")
        return

    averages = [student["average"] for student in results]

    class_average = sum(averages) / len(averages)

    highest = max(results, key=lambda x: x["average"])
    lowest = min(results, key=lambda x: x["average"])

    print("\n" + "=" * 50)
    print("            CLASS STATISTICS")
    print("=" * 50)

    print(f"Total Students : {len(results)}")
    print(f"Class Average  : {class_average:.2f}")

    print(
        f"Highest Score  : {highest['average']:.2f} "
        f"({highest['name']})"
    )

    print(
        f"Lowest Score   : {lowest['average']:.2f} "
        f"({lowest['name']})"
    )

    print("=" * 50)


# ------------------------------------------
# Function to search student
# ------------------------------------------
def search_student(results):

    if len(results) == 0:
        print("No records available!")
        return

    search_name = input("Enter student name to search: ").lower()

    found = False

    for student in results:

        if student["name"].lower() == search_name:

            print("\nStudent Found!")
            print("-" * 40)

            print(f"Name    : {student['name']}")
            print(f"Average : {student['average']:.2f}")
            print(f"Grade   : {student['grade']}")
            print(f"Comment : {student['comment']}")

            found = True
            break

    if not found:
        print("Student not found!")


# ------------------------------------------
# Function to save results to file
# ------------------------------------------
def save_results(results):

    try:
        file = open("results_sample.txt", "w")

        file.write("STUDENT GRADE CALCULATOR RESULTS\n")
        file.write("=" * 50 + "\n")

        for student in results:

            file.write(f"Name    : {student['name']}\n")
            file.write(f"Average : {student['average']:.2f}\n")
            file.write(f"Grade   : {student['grade']}\n")
            file.write(f"Comment : {student['comment']}\n")
            file.write("-" * 50 + "\n")

        file.close()

        print("Results saved successfully!")

    except:
        print("Error saving file!")


# ------------------------------------------
# Main Program
# ------------------------------------------
def main():

    results = []

    while True:

        print("\n" + "=" * 50)
        print("      STUDENT GRADE CALCULATOR")
        print("=" * 50)

        print("1. Add Student")
        print("2. Display Results")
        print("3. Display Statistics")
        print("4. Search Student")
        print("5. Save Results")
        print("6. Exit")

        choice = input("Enter your choice: ")

        # ----------------------------------
        # Add Student
        # ----------------------------------
        if choice == "1":

            name = input("Enter student name: ")

            while name.strip() == "":
                print("Name cannot be empty!")
                name = input("Enter student name: ")

            math = get_valid_marks("Math")
            science = get_valid_marks("Science")
            english = get_valid_marks("English")

            average = (math + science + english) / 3

            grade, comment = calculate_grade(average)

            student_data = {
                "name": name,
                "marks": [math, science, english],
                "average": average,
                "grade": grade,
                "comment": comment
            }

            results.append(student_data)

            print("Student added successfully!")

        # ----------------------------------
        # Display Results
        # ----------------------------------
        elif choice == "2":
            display_results(results)

        # ----------------------------------
        # Display Statistics
        # ----------------------------------
        elif choice == "3":
            display_statistics(results)

        # ----------------------------------
        # Search Student
        # ----------------------------------
        elif choice == "4":
            search_student(results)

        # ----------------------------------
        # Save Results
        # ----------------------------------
        elif choice == "5":
            save_results(results)

        # ----------------------------------
        # Exit Program
        # ----------------------------------
        elif choice == "6":

            print("\nThank you for using Grade Calculator!")
            break

        # ----------------------------------
        # Invalid Choice
        # ----------------------------------
        else:
            print("Invalid choice! Please select from 1-6.")


# ------------------------------------------
# Run Program
# ------------------------------------------
if __name__ == "__main__":
    main()