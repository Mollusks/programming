# Michael McCarty
# 12/1/2026
# Roller Coaster Checker

height = int(input("Height in inches: "))
age = int(input("Age: "))

if height >= 48:
    if age >= 10:
        print("You can ride!")
    else:
        print("Sorry, you cannot ride.")
else:
    print("Sorry, you cannot ride.")
