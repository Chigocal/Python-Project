import os
os.chdir(os.path.dirname(__file__))


with open("/Users/user/Documents/Coding/Python Project/day_24/Mail Merge Project Start/input/Names/invited_names.txt", mode="r") as names_file:
    content = names_file.readlines()
    for names in content:
        invited_names = names.strip()

    
        with open("/Users/user/Documents/Coding/Python Project/day_24/Mail Merge Project Start/input/letters/starting_letter.txt", mode="r") as starting_letter_file:
            starting_letter = starting_letter_file.read()
        
        if "[name]" in starting_letter:
            new_letter = starting_letter.replace("[name]", invited_names)

            with open(f"/Users/user/Documents/Coding/Python Project/day_24/Mail Merge Project Start/Output/ReadyTosend/{invited_names}.txt", mode="w") as new_letter_file:
            
                new_letter_file.write(new_letter)
    

                new_letter_file.close()
            starting_letter_file.close()
    names_file.close()

#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt


#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp