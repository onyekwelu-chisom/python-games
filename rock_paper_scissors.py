
import random

options = ["rock", "paper", "scissors"]

player_count = 0
computer_count = 0
draw_count = 0

while True:

	player = input("choose rock, paper, or scissors: ")

	computer = random.choice(options)

	print("computer chose:", computer)

	if player == computer:
		print("Draw!")
		draw_count = draw_count + 1

	elif player == "rock" and computer == "scissors" or \
			player == "paper" and computer == "rock" or \
			player == "scissors" and computer == "paper":

		print("You win!")

		player_count = player_count + 1

	else:
		print("Computer wins!")

		computer_count = computer_count + 1

	choice = input("Play again? (y/n): ")

	if choice == "n":
		print("Thanks for playing!")



		print("You won", player_count, "times.")

		print("Draw:", draw_count, "times.")
		print("Computer won", computer_count, "times.")
		break
