student_grades = {
    "Abebe": 85,
    "Sara": 92,
    "Dawit": 76
}

name = input("Enter the student's name: ")
def get_grade(student_grades, name):
    try:
        grade = student_grades[name]
        return f"{name}'s grade is: {grade}"
    except KeyError:
        return "Student not found in the system."

print(get_grade(student_grades, name))