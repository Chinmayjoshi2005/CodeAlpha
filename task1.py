import random

# Predefined word list (5 words only)
words = ["python", "apple", "hangman", "computer", "keyboard"]

# Select a random word
word = random.choice(words)
guessed = []
wrong_guesses = 0
max_guesses = 6

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print(f"You have {max_guesses} chances.\n")

# Function to display current progress
def display_word():
    return " ".join([letter if letter in guessed else "_" for letter in word])

# Game loop
while wrong_guesses < max_guesses and not all(l in guessed for l in word):
    print(display_word())
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.\n")
        continue

    if guess in guessed:
        print("You already guessed that letter.\n")
        continue

    if guess in word:
        guessed.append(guess)
        print("Correct!\n")
    else:
        wrong_guesses += 1
        print(f"Wrong! You have {max_guesses - wrong_guesses} chances left.\n")

# Game result
if all(l in guessed for l in word):
    print(f"Congratulations! You guessed the word: {word}")
else:
    print(f"Game Over! The word was: {word}")