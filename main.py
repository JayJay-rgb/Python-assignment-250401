from grade_checker import *
from logic import *
from output import *

def main():

    while True:
        name = get_student_name()
        score = get_student_score()
        grading = grade(score)
        display_result(name,score, grading)

        if not ask_continue():
            print("Goodbye \n")
            break


if __name__ == "__main__":
    main()
