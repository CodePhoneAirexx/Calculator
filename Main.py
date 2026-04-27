num1 = float(input("Enter first number: "))
Math = input("Select action (+, -, *, /, %): ")
num2 = float(input("Enter the second number: "))

if Math == "+":
    print(num1 + num2)
elif Math == "-":
    print(num1 - num2)
elif Math == "*":
    print(num1 * num2)
elif Math == "/":
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Error: division by zero!")
elif Math == "%":
    print(num1 % num2)
else:
    print("Invalid operation")

print("/nPress Enter to exit...")
