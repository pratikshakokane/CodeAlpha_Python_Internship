
import random

# List of five predefined words
words = ["python", "computer", "apple", "student", "program"]

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
attempts_remaining = 6

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")

# Main game loop
while attempts_remaining > 0:

    # Display the current word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Attempts remaining:", attempts_remaining)

    # Check whether the player has won
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        break

    # Ask the player to enter a letter
    guess = input("Guess a letter: ").lower()

    # Validate the input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    # Check for repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    # Store the guessed letter
    guessed_letters.append(guess)

    # Check whether the letter is correct
    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts_remaining -= 1

# Display the final result
else:
    print("\nGame Over!")
    print("The correct word was:", secret_word)
