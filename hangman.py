import random

# 5 predefined words
words = ["apple", "tiger", "chair", "house", "plant"]

# Random word selection
word = random.choice(words)

# Display for hidden word
display = ["_"] * len(word)

# Store guessed letters
guessed_letters = []

# Wrong guess count
wrong_guesses = 0
max_wrong = 6

print("🎮 Welcome to Hangman Game!")

while wrong_guesses < max_wrong and "_" in display:
    print("\nWord:", " ".join(display))
    print("Wrong guesses left:", max_wrong - wrong_guesses)

    guess = input("Enter a letter: ").lower()

    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single alphabet.")
        continue

    # Already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    # Check if letter exists
    if guess in word:
        print("✅ Correct Guess!")

        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        wrong_guesses += 1
        print("❌ Wrong Guess!")

# Final result
if "_" not in display:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n💀 Game Over!")
    print("The correct word was:", word)