# Student Marks Analysis System

def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def student_report():
    print("===== STUDENT MARKS ANALYSIS SYSTEM =====")

    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")

    subjects = ["Python", "Java", "DBMS", "OS", "Networks"]
    marks = {}

    for subject in subjects:
        mark = float(input(f"Enter {subject} marks (0-100): "))

        while mark < 0 or mark > 100:
            print("Please enter marks between 0 and 100.")
            mark = float(input(f"Enter {subject} marks: "))

        marks[subject] = mark

    total = sum(marks.values())
    average = total / len(subjects)
    grade = calculate_grade(average)

    if all(mark >= 35 for mark in marks.values()):
        status = "PASS"
    else:
        status = "FAIL"

    print("\n===== STUDENT PERFORMANCE REPORT =====")
    print("Name:", name)
    print("Roll Number:", roll_no)

    print("\nSubject-wise Marks:")
    for subject, mark in marks.items():
        print(subject, ":", mark)

    print("\nTotal Marks:", total, "/ 500")
    print("Average:", round(average, 2), "%")
    print("Grade:", grade)
    print("Result:", status)


student_report() 