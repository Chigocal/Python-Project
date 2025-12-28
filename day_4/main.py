
#print(random.randint(1,10))
#print(random.random()*10)
#print(random.uniform(1,10))


#print('Welcome to Coin Flip!')
#choice = input('Are you ready? Yes or No..\n').lower()

#if choice =='yes':
#	random = random.randint(0,1)
#	print(random)
#	if random == 1:
#		print('You choosed Head')
#	else:
#		print('You choosed Tail')
#		
#elif choice =='no':
#	print('Giddy your ass up')
#else:
#	print('Try again')

#fruits = ['orange' , 'Mango']
#fruits[1] = 'pear'
#fruits.append('cashew')
#fruits.extend(['banana','pawpaw','lemon'])
#print(fruits)

#print('Who is paying the bill')
#choice = input('Are you ready to choose? Yes Or No...\n').lower()
#friends = ['Alice','Bob','Charlie','David','Emmanuel']
#random = random.randint(0,len(friends)-1)

#if choice == 'yes':
#	print(friends[random])
#elif choice == 'no':
#	print('Giddy your ass up')
#else:
#	print('Try again')


def game():
	import random
	choice = int(input('What do you choose? Type 0 for Rock, 1 for paper and 2 for scissors.\n   '))
	rock = '''   _______
	---'   ____)
	      (_____)
	      (_____)
	      (____)
	---.__(___)'''
	
	paper = '''    _______
	---'   ____)____
	          ______)
	          _______)
	         _______)
	---.__________)'''
	
	scissors = '''    _______
	---'   ____)____
	          ______)
	       __________)
	      (____)
	---.__(___)'''
	g_choice = [rock , paper , scissors]
	random = random.randint(0,len(g_choice)-1)
	
	if choice == 0:
		print(g_choice[choice])
	elif choice == 1:
		print(g_choice[choice])
	elif choice == 2:
		print(g_choice[choice])
	else:
		print('Invalid choice,Try again')
		quit()
		
		
	print('Computer chose:')
	print(g_choice[random])
	if g_choice[random] == g_choice[0]:
	   if g_choice[choice] == g_choice[0]:
		   print('It is a draw')
	   elif g_choice[choice] == g_choice[1]:
		    print('You Win')
	   elif g_choice[choice] == g_choice[2]:
			  print('You Lose')
		
			
	elif g_choice[random] == g_choice[1]:
		if g_choice[choice] == g_choice[0]:
			print('You Lose')
		elif g_choice[choice] == g_choice[1]:
			print('It is a draw')
		elif g_choice[choice] == g_choice[2]:
			print('You Win')
		
			
	
	else:
		if g_choice[choice] == g_choice[0]:
			print('You Win')
		elif g_choice[choice] == g_choice[1]:
			print('You Lose')
		elif g_choice[choice] == g_choice[2]:
			print('It is a draw')
	
			
	restart = input('Do you want to start again? Yes or No: ').lower()
	if restart == 'yes':
		print('\n'*2)
		game()
	else:
		print('Game Over')
		
game()