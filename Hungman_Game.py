import random

# Step 1: Predefined word list (exactly 5 words)
words = ["apple", "table", "chair", "plant", "light"]

# Step 2: Random word selection
word = random.choice(words)

# Step 3: Game setup
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

# Create blank display
display = ["_"] * len(word)

print("HANGMAN GAME")
print("Guess the word letter by letter")

# Step 4: Game loop
while wrong_guesses < max_wrong:
    
    print("\nWord:", " ".join(display))
    print("Wrong attempts left:", max_wrong - wrong_guesses)

    guess = input("Enter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Enter a single valid letter")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Correct guess")
    else:
        wrong_guesses += 1
        print("Wrong guess")

    # Check win condition
    if "_" not in display:
        print("\nYou won")
        print("Word was:", word)
        break

# Step 5: Lose condition
if "_" in display:
    print("\nYou lost")
    print("Word was:", word)