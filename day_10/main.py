#def format_name(f_name,l_name):
#	
#	formated_f_name = f_name.title()
#	formated_l_name = l_name.title()
#	return(f'{formated_f_name} {formated_l_name}')
#	
#formated_string = format_name('Chigozie','Caleb')
#print(formated_string)
#	

def caleb_calculator():
	print("Welcome to Caleb's Calculator!🫶🏻")
	start_number = float(input("What's the first number?: "))
	
	def my_calculator(first_number):
		operation = input('+\n-\n*\n/\nPick an operation: ')
		next_number = float(input("What's the next number?: "))
	
		if operation == '+':
			solution =  first_number + next_number
		elif operation == '-':
			solution =  first_number - next_number
		elif operation == '*':
			solution =  first_number * next_number
		elif operation == '/':
			if next_number == 0:
				return 'Cannot divide by zero'
			else:
				solution =  first_number / next_number
		else:
			return 'Invalid Input, Try again!🫶🏻'
	
		print(f'{first_number} {operation} {next_number} = {solution}')
		choice = input(f"Type 'y' to continue calculating with {solution}, or type 'n' to start a new calculation: ").lower()
		if choice == 'y':
			start_number = solution
			my_calculator(start_number)
		elif choice == 'n':
			print('\n'*100)
			caleb_calculator()
		else:
			print('Invalid Input, Try again!🫶🏻')
	
	my_calculator(start_number)
	
	
caleb_calculator()



