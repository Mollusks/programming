# Name: Michael McCarty
# Date: December 14th, 2026
# Program: Letter Grader

def letter_grade():
    score = int(input("Score: "))
    if score >= 90:
        print("Letter grade: A")
    elif score >= 80:
        print("Letter grade: B")
    elif score >= 70:
        print("Letter grade: C")
    elif score >= 60:
        print("Letter grade: D")
    else:
        print("Letter grade: F")
    return

letter_grade()