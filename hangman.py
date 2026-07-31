import random

# Step 1: Predefined list of words
words = ["python", "apple", "chair", "table", "robot"]

# Step 2: Randomly select a word
secret_word = random.choice(words)

# Step 3: Create display list with underscores
display = ["_"] * len(secret_word)

# Step 4: Game variables
attempts = 6
guessed_letters = []

# Step 5: Game start message
print("===================================")
print("      Welcome to Hangman Game      ")
print("===================================")
print("Word has", len(secret_word), "letters")
print("You have", attempts, "incorrect guesses allowed")

# Step 6: Main game loop
while attempts > 0 and "_" in display:

    print("\n-----------------------------------")
    print("Current Word:", " ".join(display))
    print("Guessed Letters:", guessed_letters)
    print("Attempts Remaining:", attempts)

    # Take user input
    guess = input("Enter a letter: ").lower().strip()

    # Validation: Empty input
    if guess == "":
        print("Please enter a letter.")
        continue

    # Validation: Single alphabet only
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one valid letter (a-z).")
        continue

    # Check if letter already guessed
    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in secret_word:
        print("Correct Guess!")

        # Update display (handles repeated letters)
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess

    else:
        attempts -= 1
        print("Wrong Guess!")

# Step 7: Display Result
print("\n===================================")

if "_" not in display:
    print("Congratulations! You Won!")
    print("The word was:", secret_word)
else:
    print("Game Over! You Lost!")
    print("The correct word was:", secret_word)

print("===================================")