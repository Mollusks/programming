# Name: Michael McCarty
# Date: December 14th, 2026
# Program: Tip calculator

def calculate_tip():
    bill = float(input("Bill amount: "))
    percent = int(input("Tip percent: "))
    tip = bill*(percent/100)
    total = bill + tip
    print(f"Tip: {tip:.2f}")
    print(f"Total: {total:.2f}")
calculate_tip()