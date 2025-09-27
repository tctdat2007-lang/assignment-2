name = input("What is your name?")
print("hello" + name)

radius = input("Type the radius of the circle: ")
area = 3,14 * radius
print ("the area is:", area)

length = float(input("Type the length of the circle: "))
width = float(input("Type the width of the circle: "))
area = length * width
perimeter = 2 * (length + width)
print ("the perimeter is:", perimeter)
print("the area is:", area)

a = float(input("type the first number: "))
b = float(input("type the second number: "))
c = float(input("type the third number: "))
sum = a + b + c
product = a * b * c
average = (a + b + c) / 3
print("the sum is:", sum)
print("the product is:", product)
print("the average is:", average)

talents = float(input("Enter talents: "))
pounds = float(input("Enter pounds: "))
lots = float(input("Enter lots: "))
grams = (talents * 20 * 32 + pounds * 32 + lots) * 13.3
kilograms = int(grams // 1000)
grams = grams % 1000

print("The weight in modern units:")
print(f"{kilograms} kilograms and {grams:.2f} grams.")
