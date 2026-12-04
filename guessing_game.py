import random

secret_number = random.randint(1, 10)

count = 0

while True:

	guess = int(input("Guess a number between 1 and 10: "))

	count = count + 1

	if guess == secret_number:
		print("Correct! You win!")
		print("It took you", count, "guesses.")
		print("Thanks for playing!")
		break

	elif guess < secret_number:
		print("Too low!")

	else: 
		print("Too high!")
