import random
from words import words
import string

def get_valid_word(words):
    # assigns a random word string to the variable
    word = random.choice(words)
    
    # ensures only word not containing a '-' or a ' ' is selected
    while '-' in word or ' ' in word:
        word = random.choice(words)
    
    return word.upper()

def hangman():
    word = get_valid_word(words)
    
    # assigns the random word in the form of a set to the variable. eg: {'W', 'O', 'R', 'D', 'S'}
    word_letters = set(word)

    # Gives the set of all Uppercase ASCII characters. eg: {'K', 'A', 'I', 'B', 'U', 'C', 'Q', 'P', 'S', 'J', 'L', 'N', 'T', 'F', 'Z', 'W', 'H', 'V', 'G', 'Y', 'D', 'M', 'X', 'E', 'O', 'R'}
    alphabet = set(string.ascii_uppercase)

    # Letters guessed by the user
    used_letters = set()

    lives = 7

    while len(word_letters) > 0 and lives > 0:
        print(f"You have {lives} lives left. used letters: {' '.join(used_letters)}")

        # assigns the letter to this variable if it is present in the random word, else assigns '-'
        word_list = [letter if letter in used_letters else '-' for letter in word]
        
        print(f"Current word: {word_list}")

        user_letter = input('Guess a letter: ').upper()

        if user_letter in alphabet - used_letters:
            used_letters.add(user_letter)
            if user_letter in word_letters:
                word_letters.remove(user_letter)
                print('')

            else:
                lives = lives - 1
                print(f"Your letter '{user_letter}' is not in the word.")

        elif user_letter in used_letters:
            print("You have already used that letter, make another guess")

        else: 
            print("This is not a valid letter.")

    if lives == 0:
        print(f"You Died!, Sorry the word was {word}")
    else:
        print(f"Yay!, You guessed the word {word} correctly!")

if __name__ == '__main__':
    hangman()