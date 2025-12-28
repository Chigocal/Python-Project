#enemies = 1
#def increase_enemies():
#	global enemies
#	enemies +=1
#	print(enemies)
#increase_enemies()

import random

print("Welcome to the Number Guessing Game!🫶🏻")
print("I'm thinking of a number between 1 and 100.")
game_level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
number_of_attempts = 0
if game_level =='hard':
	number_of_attempts = 5
elif game_level == 'easy':
	number_of_attempts = 10
else:
	print('Invalid Input, Try again!🫶🏻')
	exit()

def attempts_remaining():
	global number_of_attempts
	number_of_attempts -= 1
	
computer_number = random.randint(1,100)

def easy_and_hard_level(easy_or_hard):
	if game_level == easy_or_hard:
		if number_of_attempts != 0:
			print(f"You have {number_of_attempts} attempts remaining to guess the number")
			user_guess = int(input("Make a guess: "))
			if user_guess > computer_number:
				print("Too high.")
				print('Guess again.')
				attempts_remaining()
				easy_and_hard_level(game_level)
			elif user_guess < computer_number:
				print("Too low.")
				print('Guess again')
				attempts_remaining()
				easy_and_hard_level(game_level)
			
			elif user_guess == computer_number:
				print(f'You got it! The answer was {computer_number}.')
					
		else:
				print("You've run out of guesses. Refresh the page to run again")

easy_and_hard_level(game_level)
	