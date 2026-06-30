import random

words = ["python" , "java" , "c" , "c++" , "rust" , "html" , "css", "js"]

word = random.choice(words)

guessed_letters = []
attempts = 7

print("_________________")
print("   Hangman Game")
print("_________________")
print("Guess the word one letter at a time")
print("you have", attempts, "wrong guesses.\n")

while attempts > 0:
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_"
    print("\n word:", display_word)

    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    
    if len(guess) != 1:
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print(" Correct Guess!")
    else:
        attempts -= 1
        print(" Wrong Guess!")
        print("Remaining Attempts:", attempts)


if attempts == 0:
    print("\nGame Over!")
    print("The correct word was:", word)
