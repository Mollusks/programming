# Michael McCarty
# November 24th, 2026
# Step04

#Problem 1
for i in range(1,11):
    print(i)

#Problem 2
while i < 10:
    print(i)
    i = i+1

#Problem 3
for i in range(2,21, 2):
    print(i)

#Problem 4
total = 0
for number in range(1,101):
   total = total + number
print(f"Your total is {total}")

#Problem 5
PASSWORD = "python123"
guess = input("Enter the Password: ")

while guess != PASSWORD:
    print("Try Again!")
    guess = input("Enter the Password: ")

print("Access Granted!")

#Problem 6
NUMBER = int(input("Enter a number: "))

print(f"{NUMBER} x 1 = ", (NUMBER * 1))
print(f"{NUMBER} x 2 = ", (NUMBER * 2))
print(f"{NUMBER} x 3 = ", (NUMBER * 3))
print(f"{NUMBER} x 4 = ", (NUMBER * 4))
print(f"{NUMBER} x 5 = ", (NUMBER * 5))
print(f"{NUMBER} x 6 = ", (NUMBER * 6))
print(f"{NUMBER} x 7 = ", (NUMBER * 7))
print(f"{NUMBER} x 8 = ", (NUMBER * 8))
print(f"{NUMBER} x 9 = ", (NUMBER * 9))
print(f"{NUMBER} x 10 = ", (NUMBER * 10))

#Problem 7
pick = int(input("Enter a number (0 to stop): "))
totals = 0
while pick != 0:
    totals = totals + pick
    pick = int(input("Enter a number (0 to stop): "))
print(f"The total is", totals)

#Problem 8
COUNTDOWN = int(input("Count down from: "))

for i in range(COUNTDOWN, 0, -1):
    print(i)
print("Liftoff!")

#Problem 9
enter = int(input("Enter a number (0 to stop): "))
while enter != 0:
    if enter > 0:
        print("Positive")
        enter = int(input("Enter a number (0 to stop): "))
    else:
        print("Negative")
        enter = int(input("Enter a number (0 to stop): "))
print("All done.")

#Problem 10
test = 0
for i in range(5):
    score = int(input("Test score: "))
    test = test + score
test_score = test/5
print(f"Average: {test_score}")

#Problem 11
ur = int(input("Rate this movie (1-10): "))
while ur < 1 or ur > 10:
    print("Please enter 1 to 10")
    ur = int(input("Rate this movie (1-10): "))
print(f"Your rating {ur}")

#Problem 12
name = input("Player name: ")
points = int(input("Points scored: "))
bar = ""
for _ in range(points):
    bar = bar + "*"
print(f"{name}: {bar}")

#Problem 13
picks = int(input("Enter a number (0 to stop): "))
totaled = 0
counted = 0
while picks != 0:
    totaled = totaled + picks
    counted =+1
    picks = int(input("Enter a number (0 to stop): "))
print(f"You entered {counted} numbers.")
print(f"The total is {totaled}")
