# Day 4 - Exercise 5: Prime Number Check
# Preserved verbatim from original VS Code file (Screenshots/05_prime_number_output.png).

n = int(input("Enter a number: "))
if n < 2:
    print("Not a Prime Number")
else:
    count = 0

    for i in range(1, n + 1):
        if n % i == 0:
            count += 1
    if count == 2:
        print("Prime Number")
    else:
        print("Not a Prime Number")
