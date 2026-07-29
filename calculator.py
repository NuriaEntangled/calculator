first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
operation = input("Choose operation (+, -, *, /): ")
if operation == "+":
    print("Result:", first_number + second_number)
elif operation == "-":
    print("Result:", first_number - second_number)
elif operation == "*":
    print("Result:", first_number * second_number)
elif operation == "/":
    print("Result:", first_number / second_number )
else:
    print("Invalid operation")