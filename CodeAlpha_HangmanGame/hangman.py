"""
CodeAlpha Python Programming Internship - Task 1
Hangman Game

A simple text-based Hangman game where the player guesses a word
one letter at a time. The player has 6 incorrect guesses before losing.

Key Concepts Used: random, while loop, if-else, strings, lists.
"""

import random

WORDS = ["python", "hangman", "internship", "developer", "keyboard"]
MAX_INCORRECT_GUESSES = 6

HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    ---------
    """,
]


def choose_word():
    """Randomly select a word from the word list."""
    return random.choice(WORDS)


def display_progress(word, guessed_letters):
    """Show the word with guessed letters revealed and others as underscores."""
    display = [letter if letter in guessed_letters else "_" for letter in word]
    return " ".join(display)


def get_guess(guessed_letters):
    """Prompt the player for a single valid letter that hasn't been guessed yet."""
    while True:
        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed_letters:
            print("You already guessed that letter. Try a different one.")
        else:
            return guess


def play_hangman():
    print("=" * 50)
    print("Welcome to Hangman!")
    print(f"You have {MAX_INCORRECT_GUESSES} incorrect guesses allowed. Good luck!")
    print("=" * 50)

    word = choose_word()
    guessed_letters = set()
    incorrect_guesses = 0

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        print(HANGMAN_STAGES[incorrect_guesses])
        print("Word: " + display_progress(word, guessed_letters))
        print(f"Incorrect guesses: {incorrect_guesses}/{MAX_INCORRECT_GUESSES}")
        print("Guessed letters: " + ", ".join(sorted(guessed_letters)) if guessed_letters else "Guessed letters: none")

        guess = get_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            print("Correct guess!")
            if all(letter in guessed_letters for letter in word):
                print(HANGMAN_STAGES[incorrect_guesses])
                print(f"Word: {' '.join(word)}")
                print(f"\nCongratulations! You guessed the word '{word}' correctly!")
                return
        else:
            incorrect_guesses += 1
            print("Incorrect guess!")

    print(HANGMAN_STAGES[incorrect_guesses])
    print(f"\nGame over! You've run out of guesses. The word was '{word}'.")


def main():
    play_again = "y"
    while play_again == "y":
        play_hangman()
        play_again = input("\nPlay again? (y/n): ").lower().strip()

    print("Thanks for playing Hangman! Goodbye.")


if __name__ == "__main__":
    main()
