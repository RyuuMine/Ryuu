"""
Student Grade Calculator
------------------------
A simple console app that records students' scores for several subjects,
calculates each student's average and letter grade, and shows a class report.
"""


def get_grade(score):
    """Convert a numeric score (0-100) to a letter grade."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    return "F"


def read_score(prompt):
    """Ask for a score and keep asking until a valid number (0-100) is entered."""
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            print("  Score must be between 0 and 100.")
        except ValueError:
            print("  Please enter a valid number.")


def read_positive_int(prompt):
    """Ask for a positive whole number."""
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("  Please enter a number greater than 0.")
        except ValueError:
            print("  Please enter a whole number.")


def add_student(students):
    """Collect a student's name and scores, then store the result."""
    name = input("\nStudent name: ").strip()
    if not name:
        print("  Name cannot be empty.")
        return

    subject_count = read_positive_int("Number of subjects: ")
    scores = {}
    for i in range(1, subject_count + 1):
        subject = input(f"  Subject {i} name: ").strip() or f"Subject {i}"
        scores[subject] = read_score(f"  Score for {subject} (0-100): ")

    average = sum(scores.values()) / len(scores)
    students.append(
        {"name": name, "scores": scores, "average": average, "grade": get_grade(average)}
    )
    print(f"\n  Saved! {name}'s average is {average:.2f} (Grade {get_grade(average)}).")


def show_report(students):
    """Print a report of all students and class statistics."""
    if not students:
        print("\nNo students have been added yet.")
        return

    print("\n" + "=" * 52)
    print(f"{'STUDENT GRADE REPORT':^52}")
    print("=" * 52)
    print(f"{'No.':<5}{'Name':<22}{'Average':>10}{'Grade':>8}{'Status':>7}")
    print("-" * 52)

    for i, s in enumerate(students, start=1):
        status = "Pass" if s["average"] >= 60 else "Fail"
        print(f"{i:<5}{s['name']:<22}{s['average']:>10.2f}{s['grade']:>8}{status:>7}")

    averages = [s["average"] for s in students]
    best = max(students, key=lambda s: s["average"])
    lowest = min(students, key=lambda s: s["average"])

    print("-" * 52)
    print(f"Class average : {sum(averages) / len(averages):.2f}")
    print(f"Top student   : {best['name']} ({best['average']:.2f})")
    print(f"Lowest score  : {lowest['name']} ({lowest['average']:.2f})")
    print("=" * 52)


def show_details(students):
    """Show the per-subject scores of one student."""
    if not students:
        print("\nNo students have been added yet.")
        return

    name = input("\nEnter student name: ").strip().lower()
    for s in students:
        if s["name"].lower() == name:
            print(f"\nScores for {s['name']}:")
            for subject, score in s["scores"].items():
                print(f"  {subject:<20}{score:>6.1f}  ({get_grade(score)})")
            print(f"  {'Average':<20}{s['average']:>6.2f}  ({s['grade']})")
            return
    print("  Student not found.")


def main():
    students = []
    menu = """
===== STUDENT GRADE CALCULATOR =====
1. Add a student
2. Show class report
3. Show a student's details
4. Exit
"""
    while True:
        print(menu)
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_report(students)
        elif choice == "3":
            show_details(students)
        elif choice == "4":
            print("\nGoodbye!")
            break
        else:
            print("  Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
