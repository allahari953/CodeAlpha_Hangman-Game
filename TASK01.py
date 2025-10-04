import random

# Predefined list of words
word_list = ["python", "hangman", "code", "program", "intern"]

# Randomly choose a word
chosen_word = random.choice(word_list)
word_display = ['_'] * len(chosen_word)
guessed_letters = []
attempts = 6

print("🎮 Welcome to Hangman!")
print("You have 6 chances to guess the word.\n")

# Game loop
while attempts > 0 and '_' in word_display:
    print("Word:", ' '.join(word_display))
    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("❌ Please enter a single alphabetical letter.\n")
        continue

    if guess in guessed_letters:
        print("⚠️ You've already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        print("✅ Correct guess!\n")
        for i, letter in enumerate(chosen_word):
            if letter == guess:
                word_display[i] = guess
    else:
        print("❌ Incorrect guess!\n")
        attempts -= 1
        print(f"Remaining attempts: {attempts}\n")

# Game result
if '_' not in word_display:
    print(f"🎉 Congratulations! You guessed the word: {chosen_word}")
else:
    print(f"💀 You lost! The word was: {chosen_word}")
