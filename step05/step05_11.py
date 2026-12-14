# Name: Michael McCarty
# Date: December 14th, 2026
# Program: Bigger of two

def bigger():
    first = int(input("First number: "))
    second = int(input("Second number: "))
    if first > second:
        print(f"The bigger number is {first}")
    elif first == second:
        print(f"Both {first} and {second} are the same")
    else:
        print(f"The bigger number is {second}")

bigger()