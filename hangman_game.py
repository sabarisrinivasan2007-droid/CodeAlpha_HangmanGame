import random

# List of 5 predefined words
words = ["python", "computer", "school", "program", "hangman"]

# Select a random word
secret_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("===== HANGMAN GAME =====")
print("Guess the hidden word one letter at a time.")
print("You have 6 incorrect guesses.\n")

while wrong_guesses < max_wrong_guesses:
    display_word = ""

    # Show guessed letters and blanks
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)
    print("Incorrect guesses left:", max_wrong_guesses - wrong_guesses)

    # Check whether the player has guessed the whole word
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You guessed the word:", secret_word)
        break

    guess = input("Enter one letter: ").lower().strip()

    # Validate the input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try another.\n")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!\n")
    else:
        wrong_guesses += 1
        print("Wrong guess!\n")

else:
    print("\nGame over! The word was:", secret_word)

print("\nThank you for playing Hangman!")
