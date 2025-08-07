def get_marks():
    try:
        marks = int(input("Enter your marks (0-100): "))
        if marks < 0 or marks > 100:
            print("Error: Marks must be between 0 and 100.")
            return get_marks()
        return marks
    except ValueError:
        print("Error: Please enter a valid number.")
        return get_marks()

def get_grade(marks):
    if marks >= 75:
        return "A"
    elif marks >= 65:
        return "B"
    elif marks >= 55:
        return "C"
    elif marks >= 35:
        return "S"
    else:
        return "F"


marks = get_marks()
grade = get_grade(marks)
print(f"Your grade is: {grade}")
