# Michael McCarty
# 12/1/2026
# Tiket Price Calculator

age = int(input("Age: "))

if age >= 65:
    price = 6
elif age < 12:
    price = 5
else:
    price = 10
print(f"Ticket price: ${price}")
