def display_student(name, student_id, major):

    print("Student Information")
    print("-------------------")
    print("Name:", name)
    print("ID:", student_id)
    print("Major:", major)

def calculate_grade(score):

    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


display_student("John Smith", 1001, "Computer Science")
print("Grade:", calculate_grade(85))