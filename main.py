import database as db


def ask_text(prompt, letters_only=False):
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field is required.")
            continue
        if letters_only and not all(ch.isalpha() or ch.isspace() for ch in value):
            print("Please enter letters only (no numbers).")
            continue
        return value


def ask_number(prompt, minimum, maximum, number_type=int):
    while True:
        try:
            value = number_type(input(prompt))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Value must be between {minimum} and {maximum}.")


def show(students):
    if not students:
        print("No students found.")
        return
    for s in students:
        print(f"{s['id']}. {s['name']} | age {s['age']} | {s['department']} | grade {s['grade']}")


def add():
    db.add_student(
        ask_text("Name: ", letters_only=True),
        ask_number("Age (16-80): ", 16, 80),
        ask_text("Department: ", letters_only=True).upper(),
        ask_number("Grade (0-100): ", 0, 100, float),
    )
    print("Student added.")


def list_all():
    show(db.get_students())


def search():
    show(db.search_students(ask_text("Search name: ")))


def update():
    student_id = ask_number("Student ID: ", 1, 10**9)
    grade = ask_number("New grade (0-100): ", 0, 100, float)
    print("Grade updated." if db.update_grade(student_id, grade) else "ID not found.")


def delete():
    student_id = ask_number("Student ID: ", 1, 10**9)
    if input("Are you sure? (y/n): ").strip().lower() != "y":
        print("Cancelled.")
        return
    print("Student deleted." if db.delete_student(student_id) else "ID not found.")


def report():
    rows = db.department_report()
    if not rows:
        print("No students found.")
    for r in rows:
        print(f"{r['department']}: {r['total']} students, average {r['average']}")


MENU = {
    "1": ("Add student", add),
    "2": ("Show all students", list_all),
    "3": ("Search by name", search),
    "4": ("Update grade", update),
    "5": ("Delete student", delete),
    "6": ("Department report", report),
}


def main():
    db.create_table()
    while True:
        print("\n=== Student Management System ===")
        for key, (label, _) in MENU.items():
            print(f"{key}. {label}")
        print("0. Exit")

        choice = input("Choose: ").strip()
        if choice == "0":
            break
        if choice in MENU:
            MENU[choice][1]()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
