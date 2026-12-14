# Name: Michael McCarty
# Date: December 14th, 2026
# Program: Rectangular area and perimeter calculater

def calculate_area(width, height):
    area = width * height
    return area

def calculate_perimeter(wdith, height):
    perimeter = (wdith *2) + (height * 2)
    return perimeter

width = float(input("Width: "))
height = float(input("Height: "))
area = calculate_area(width, height)
perimeter = calculate_perimeter(width, height)

print(f"Area: {area}")
print(f"Perimeter: {perimeter}")