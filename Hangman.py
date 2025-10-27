import random

# List of possible words
words = ['python', 'java', 'program', 'engineer', 'alpha']
word = random.choice(words)
guessed = ['_'] * len(word)
tries = 6

print("Welcome to Hangman Game!")
while tries > 0 and '_' in guessed:
    print("\nWord: ", ' '.join(guessed))
    guess = input("Enter a letter: ").lower()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        tries -= 1
        print("Wrong guess! Attempts left:", tries)

if '_' not in guessed:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nYou lost! The correct word was:", word)
