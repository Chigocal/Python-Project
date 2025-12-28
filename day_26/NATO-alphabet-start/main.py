import pandas

#TODO 1. Create a dictionary in this format:

alphabet_Dataframe = pandas.read_csv("./day_26/NATO-alphabet-start/nato_phonetic_alphabet.csv")
alphabet_dict = {row.letter:row.code for (index,row) in alphabet_Dataframe.iterrows()}

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
def generate_NATO_list():
    user_input = input("Enter a word: ").upper()
    try:
        NATO_list = [alphabet_dict[letter] for letter in user_input]
        print(NATO_list)

    except KeyError:
        print("Sorry, only letters in the alphabet please")
        generate_NATO_list()

generate_NATO_list()

    
