alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
print('Welcome to Caesar Cipher🫶🏻!')
def caesar_cipher():
	direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
	text = input('Type your message;\n').lower()
	shift = int(input('Type the shift number:\n'))

	def caesar(original_text,shift_amount,encode_or_decode):
		output_text = ''
		letters_only = ''
		non_letters_only = ''
		if encode_or_decode == 'decode':
			shift_amount *= -1
		
		for letter in original_text:
			if letter in alphabet:
				letters_only += letter
			else:
				non_letters_only += letter
		for char in letters_only:
				
			shifted_position = alphabet.index(char) + shift_amount
			shifted_position %= len(alphabet)
			output_text += alphabet[shifted_position]
		print(f'Here is the {encode_or_decode} result: {output_text}{non_letters_only}')
	
	caesar(text,shift,direction)
	
	choice = input("Type 'yes' if you want to go again. Otherwise type 'no'\n").lower()
	if choice == 'yes':
		caesar_cipher()
	else:
		print('Goodbye🫶🏻!')
		
caesar_cipher()	
