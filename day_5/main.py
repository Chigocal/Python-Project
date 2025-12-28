#fruits = ['Apple','Mango','Pear']
#for fruit in fruits:
#	print(fruit)
#	print(fruit + ' pie')

#student_scores = [150, 142,120,171,184,149,24,59,68,199,78,65,89,86]
#print(max(student_scores))
#max_score = 0
#for score in student_scores:
#	if score > max_score:
#		max_score = score
#print(max_score)
#	
#sum = 0
#for number in range(1,101):
#	sum += number
#print(sum)


import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']



print('Welcome to the PyPassword Generator!')
nr_letters = int(input('How many letters would you like in your password?\n '))
nr_symbols= int(input('How many symbols would you like?\n '))
nr_numbers = int(input('How many numbers would you like?\n '))



rand_letter = random.choices(letters,k = nr_letters)
rand_symbol = random.choices(symbols,k = nr_symbols)	
rand_number = random.choices(numbers,k = nr_numbers)

	
password = rand_letter+rand_symbol+rand_number
print(password)
random.shuffle(password)
print(password)


PyPassword = ''
for code in password:
	PyPassword += code
print(f'Your password is {PyPassword}')