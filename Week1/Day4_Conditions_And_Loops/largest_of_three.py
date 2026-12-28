# Day 4 - Exercise 3: Largest of Three Numbers
# Preserved from original VS Code execution (Screenshots/03_largest_of_three_output.png).

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)
