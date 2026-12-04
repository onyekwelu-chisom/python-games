while True:

	num1 = float(input("Enter first number: "))
	num2 = float(input("Enter second number: "))

	operation = input("Choose +, -, *, or /: ")

	if operation == "+":
		print(num1 + num2)

	elif operation == "-":
		print(num1 - num2)

	elif operation == "*":
		print(num1 * num2)

	elif operation == "/":
		if num2 == 0:
			print("Cannot divide by zero")

		else:
			print(num1 / num2)

	else:
		print("Invalid operation")

	choice = input("Do another calculation? (y/n): ")

	if choice == "n":
		break
