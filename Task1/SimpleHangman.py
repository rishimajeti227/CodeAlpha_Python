import random

def play_hangman():
    word_list = ['yorker', 'century', 'bouncer', 'stumps', 'crease']

    word = random.choice(word_list).upper()

    guessed_letters = set()
    incorrect_guesses = 0
    max_attempts = 6

    print("Welcome to Hangman!")
    print(f"You have a strict limit of {max_attempts} incorrect guesses.")
    print("Hint: The word is something related to cricket!")

    while incorrect_guesses < max_attempts:
        display_word = "".join([char if char in guessed_letters else "_" for char in word])
        print(f"\nCurrent word: {display_word}")
        print(f"Incorrect guesses remaining: {max_attempts - incorrect_guesses}")

        if display_word == word:
            print(f"\nCongratulations! You guessed the word correctly: {word}")
            return

        guess = input("Enter a letter: ").upper()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try a different one.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print("Correct guess!")
        else:
            print("Incorrect guess!")
            incorrect_guesses += 1

    if incorrect_guesses == max_attempts:
        print(f"\nGame Over! You've used all {max_attempts} attempts. The word was: {word}")

if __name__ == "__main__":
    play_hangman()