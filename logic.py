

def grade(score):
    grade=""
    if 70 <= score <= 100:
        grade = "A"
        return f"The grade is {grade}"
    elif 60 <= score <= 69:
        grade = "B"
        return f"The grade is {grade}"
    elif 50 <= score <= 59:
        grade = "C"
        return f"The grade is {grade}"
    elif 40 <= score <= 49:
        grade = "D"
        return f"The grade is {grade}"
    elif 30 <= score <= 39:
        grade = "E"
        return f"The grade is {grade}"
    elif 0 <= score <= 29:
        grade = "F"
        return f"The grade is {grade}"