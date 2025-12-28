import random
from game_data import data
print('Welcome to Higher Lower Game!🫶🏻')
def get_random_account(data_list):
	return random.choice(data_list)
	
def format_account(account,label):
	return f"{label}: {account['name']}, a {account['description']}, from {account['country']}"
	
def compare_followers(a,b,guess):
	return (a['follower_count'] > b['follower_count'] and guess == 'A') or (b['follower_count'] > a['follower_count'] and guess == 'B')
score = 0
game_should_continue = True
	
account_a = get_random_account(data)
data.remove(account_a)

while game_should_continue == True:
	
	account_b = get_random_account(data)
	
	print(format_account(account_a,'Compare A'))
	print('\n')
	print('VS')
	print('\n')
	print(format_account(account_b,'Against B'))
	
	
	print(account_a['follower_count'])
	print(account_b['follower_count'])
	
	guess = input("Who has more followers? Type 'A' or 'B': ").upper()
	
	
	is_correct = compare_followers(account_a,account_b,guess)
	if is_correct:
		score += 1
		print(f"You're right! Current score: {score}")
		print('\n')
		
		account_a = account_b
	else:
		game_should_continue = False
		print(f"Sorry that's wrong, Final score: {score}")