# Name: Michael McCarty
# Date: December 14th, 2026
# Program: Even or Odd

def is_even():
    number = int(input("Enter a number: "))
    if number % 2 == 0:
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")
is_even()