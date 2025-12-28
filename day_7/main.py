import random
stages = [r'''+---+
  |   |
  O   |
 /|\  |
 / \  |
      |''',
r'''+---+
  |   |
  O   |
 /|\  |
 /    |
      |''',r'''+---+
  |   |
  O   |
 /|\  |
      |
      |''','''+---+
  |   |
  O   |
 /|   |
      |
      |''','''+---+
  |   |
  O   |
  |   |
      |
      |''','''+---+
  |   |
  O   |
      |
      |
      |''','''+---+
  |   |
      |
      |
      |
      |''']

word_list = ['aardvark','baboon','camel']
lives = 6
chosen_word = random.choice(word_list)
print('Welcome to HANGMAN🫶🏻!')
blanks = '-'
for placeholder in blanks:
	while len(placeholder) != len(chosen_word):
		placeholder += blanks				
print(placeholder)
game_over = False


correct_letters = []

while not game_over:
	guess = input('Guess a letter: ').lower()
	
	if guess in correct_letters:
		print(f'You have already guessed {guess}')

	display = ''
	for each_letter in chosen_word: 
		if guess == each_letter:
			display += each_letter
			correct_letters.append(guess)
		elif each_letter in correct_letters:
			display += each_letter
	
		else:
			display += blanks
		
	print(display)
	
	if not blanks in display:
		game_over = True
		print('You Win.')
	
	if guess not in chosen_word:
		lives -= 1
		print(stages[lives])
		if lives != 0:
			print(f'You choosed a wrong letter {guess} : You have {lives}/6 lives remaining')
		else:
			game_over = True
			print(f'You choosed a wrong letter {guess} : You have {lives}/6 lives')
			print(f'The correct word is {chosen_word}')
			print('You Lose')
	
	elif guess in chosen_word:
		print(stages[lives])
		print(f'You choosed a right letter : You have {lives}/6 lives remaining ')
