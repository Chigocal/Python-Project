import random
cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
def black_jack():
	game_start = input("Do you want to play a game of BlackJack? Type 'y' or 'n': ").lower()
	game_over = False
	
	if game_start == 'y':
		print('Welcome to BlackJack!🫶🏻')
		user_card = random.choices(cards,k = 2)
		current_score = sum(user_card)
		
		computer_card = random.choices(cards,k = 2)
		computer_first_card = computer_card[0]
		current_computer_score = sum(computer_card)
		print(f'  Your cards: {user_card}, current score: {current_score}')
		print(f"  Computer's first card: {computer_first_card}")
		if sum(user_card) == 21:
			print('A BlackJack. You Win!🎉')
			
		
		elif sum(computer_card) == 21:
			print('A BlackJack. You Lose!😭')
			
		elif sum(user_card) and sum(computer_card) == 21:
			print("It's a Draw!🤝")
			
			
		
		elif sum(user_card) and sum(computer_card) != 21:	
			def game_continue(current_card,user_score):
				
				user_choice = input("Type 'y' to get another card, type 'n' to pass: ").lower()
						
				if user_choice == 'y':
					new_card = random.choice(cards)
					current_card.append(new_card)
					user_score = sum(current_card)
					print(f'  Your cards: {current_card}, current score: {user_score}')
					print(f"  Computer's first card: {computer_first_card}")
					if user_score < 21:
						game_continue(user_card,current_score)
					else:
						if sum(computer_card) > user_score:		
							print(f"  Your final hand: {current_card}, final score = {user_score}")
							print(f"  Computer's final hand: {computer_card}, final score = {sum(computer_card)}.\n You Win!🎉") 
							
						elif computer_first_card < user_score:
							print(f"  Your final hand: {current_card}, final score = {user_score}")
							print(f"  Computer's final hand: {computer_card}, final score = {sum(computer_card)}.\n You Lose!😭") 
						else:
							print(f"  Your final hand: {current_card}, final score = {user_score}")
							print(f"  Computer's final hand: {computer_card}, final score = {sum(computer_card)}.\n It's Draw🤝") 
							
								
				elif user_choice == 'n':
				
					while sum(computer_card) < 17:
						computer_new_card = random.choice(cards)
						computer_card.append(computer_new_card)
					print(f"  Your final hand: {current_card}, final score = {user_score}")
					print(f"  Computer's final hand: {computer_card}, final score = {sum(computer_card)}") 
					if sum(computer_card) > user_score:
						print('You Win!🎉')
					elif sum(computer_card) < user_score:
						print('You Lose!😭')
					else:
						print("It's a Draw🤝")					
						
						
			game_continue(user_card,current_score)
	
	
	elif game_start == 'n':
			print('Giddy your ass up!🫶🏻')
	else:
			print('Invalid Input, Try again!🫶🏻')
	
	while game_start == 'y' or game_start == 'n':
		print('\n'*3)
		black_jack()
	
black_jack()