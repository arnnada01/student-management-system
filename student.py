"""Student Management System: marks, totals, percentages and grades."""
FILE_NAME = "students.txt"
SUBJECTS = ["English", "Maths", "Science"]  # each out of 100
students = []


def ask_text(prompt):
    while True:
        text = input(prompt).strip()
        if text and "|" not in text:
            return text
        print("Enter some text, without the | symbol.")


def ask_marks(subject):
    while True:
        try:
            marks = int(input(f"{subject} marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
        except ValueError:
            pass
        print("Enter a whole number from 0 to 100.")


def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 45:
        return "C"
    elif percentage >= 33:
        return "D"
    return "F"


def find_student(roll):
    for s in students:
        if s["roll"].lower() == roll.lower():
            return s
    return None


def save_data():
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for s in students:
            marks = "|".join(str(m) for m in s["marks"])
            f.write(f"{s['roll']}|{s['name']}|{marks}\n")


def load_data():
    try:
        with open(FILE_NAME, encoding="utf-8") as f:
            for line in f:
                roll, name, *marks = line.strip().split("|")
                students.append({"roll": roll, "name": name,
                                 "marks": [int(m) for m in marks]})
    except FileNotFoundError:
        pass  # first run, no file yet


def show_student(s):
    total = sum(s["marks"])
    percentage = total / len(SUBJECTS)
    print(f"Roll: {s['roll']} | Name: {s['name']} | "
          f"Total: {total}/{len(SUBJECTS) * 100} | "
          f"{percentage:.2f}% | Grade: {get_grade(percentage)}")


def add_student():
    roll = ask_text("Roll number: ")
    if find_student(roll):
        print("That roll number already exists.")
        return
    name = ask_text("Name: ")
    marks = [ask_marks(subject) for subject in SUBJECTS]
    students.append({"roll": roll, "name": name, "marks": marks})
    save_data()
    print("Student added.")


def view_students():
    if not students:
        print("No students added yet.")
    for s in students:
        show_student(s)


def search_student():
    s = find_student(ask_text("Roll number: "))
    if s:
        show_student(s)
    else:
        print("Student not found.")


def delete_student():
    s = find_student(ask_text("Roll number: "))
    if not s:
        print("Student not found.")
        return
    students.remove(s)
    save_data()
    print("Student deleted.")


def main():
    load_data()
    while True:
        print("\n1. Add  2. View all  3. Search  4. Delete  5. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
