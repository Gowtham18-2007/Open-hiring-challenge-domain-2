a = float(input("First number: "))
op = input("Operator (+, -, *, /): ").strip()
b = float(input("Second number: "))
if op == "+": result = a + b
elif op == "-": result = a - b
elif op == "*": result = a * b
elif op == "/" and b != 0: result = a / b
else:
    print("Invalid operator or division by zero.")
    raise SystemExit
print("Result:", result)
