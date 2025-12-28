
#height = float(input('Enter the height of the person '))
#bill=0
#if height >= 120:
#	print('Can ride')
#	age= int(input('Enter the person age '))
#	
#	if age<=12:
#		bill=5
#		print(f"You'll pay ${bill} to be allowed to ride")
#		
#	elif age<=18:
#		bill=7
#		print(f"You'll pay ${bill}to be allowed to ride")
#	elif 45 <= age <= 55 :#age>= 45 and age<=55:
#		print('You can ride for free')
#	
#	else:
#		bill=12
#		print(f"You'll pay ${bill} to be allowed to ride")
#	pic = input('Do you want to take a picture? yes or no...').lower()
#	
#	if pic== 'yes':
#			bill+=3
#			print(f"You'll pay ${bill} for everything")
#else:
#	print("Can't ride")



#print('Welcome to python pizza deliveries!')
#size = input('What size pizza do you want? S,M or L:').upper()


#bill = 0
#if size == 'S':
#	bill += 15
#	print(f"it'll cost you ${bill}")
#	
#elif size == 'M':
#	bill += 20
#	print(f"it'll cost you ${bill}")
#	
#elif size == 'L':
#	bill += 25
#	print(f"it'll cost you ${bill}")
#else:
#	print('You inputted something wrong')
#	
#pepperoni = input('Do you want pepperoni on your pizza?Y or N:').upper()
#if pepperoni =='Y':
#   if size == 'S':
#      bill+=2
#      print('it costs $2 for this')
#   else:
#      bill+=3
#      print('it costs $3 for this')

#extra_cheese = input('Do you want extra cheese?Y or N:').upper()
#if extra_cheese == 'Y':
#	bill+=1
#	print(f"Your total bill is ${bill}")
#else:
#	print(f"Your total bill is ${bill}")

print(r'''
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[Caleb🧩]''')



print('Welcome to Treasure Island\nYour Mission is to find the treasure.')
road = input("You're at a cross road , Where do you want to go?\n      Type 'left' or 'right'\n").lower()

if road == 'left':
	print("You've come to a lake, There is an island in the middle of the lake")
	
	boat_swim = input("Type 'wait' for a boat, Type 'swim' to swim accross\n").lower()
	if boat_swim =='wait':
		print('You arrive at the island unharmed. There is a house with 3 doors')
		colour = input('One red, one yellow and one blue. Which colour do you need?\n').lower()
		if colour == 'yellow':
			print('You Win!')
		
		else:
			print('Game over')
	else:
		print('Game over')
		
		
else:
     print('Game over')
		

	
	