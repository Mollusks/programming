# Name: Michael McCarty
# Date: December 14th, 2026
# Program: Temperature table
celsius = 0

def to_fahrenheit(celsius):
    print("Celsius   Fahrenheit")
    for celsius in range (0, 101, 20):
        fahrenheit = celsius * 9 / 5 + 32
        print(f"{celsius:<9} {fahrenheit}")

to_fahrenheit(celsius)