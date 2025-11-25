import json
import os

DATA_FILE = "gradebook.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(courses):
    with open(DATA_FILE, "w") as f:
        json.dump(courses, f, indent=4)

def score_to_point(score):
    score = float(score)
    if score >= 85: return 4.0
    if score >= 70: return 3.0
    if score >= 55: return 2.0
    if score >= 40: return 1.0
    return 0.0

def compute_gpa(courses):
    total_points = 0
    total_credits = 0
    for c in courses:
        gp = score_to_point(c["score"])
        cr = c["credits"]
        total_points += gp * cr
        total_credits += cr
    if total_credits == 0:
        return 0
    return total_points / total_credits

def add_course(courses):
    code = input("Course code: ")
    name = input("Course name: ")
    credits = float(input("Credits: "))
    semester = input("Semester: ")
    score = float(input("Score (0-100): "))

    course = {
        "code": code,
        "name": name,
        "credits": credits,
        "semester": semester,
        "score": score
    }
    courses.append(course)
    save_data(courses)
    print("Course added!")

def show_courses(courses):
    print("\n--- All Courses ---")
    for c in courses:
        print(f"{c['code']} - {c['name']} - {c['credits']} credits - {c['semester']} - score: {c['score']}")

def main():
    courses = load_data()

    while True:
        print("\nEXTRA-A GRADEBOOK")
        print("1. Add course")
        print("2. Show courses")
        print("3. Compute GPA")
        print("4. Exit")

        choice = input("Choice: ")

        if choice == "1":
            add_course(courses)
        elif choice == "2":
            show_courses(courses)
        elif choice == "3":
            gpa = compute_gpa(courses)
            print(f"Your GPA is: {gpa:.2f}")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
