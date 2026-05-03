def get_student_name():
    name = input("Enter Student's name: ")
    return name

def get_student_score():
    while True:
        try:
            score = float(input("Enter score: "))
            if 0<= score <= 100:
                return score
            else:
                print("Please enter a number between 0 and 100")
        except ValueError:
            print("Please Enter a valid Number")

def ask_continue():
    choice = input("Would you like to enter another student grade (Y/N): ").lower()
    return choice in ("yes", "y")
