import random

WORDS = [
    "python",
    "hangman",
    "computer",
    "keyboard",
    "developer",
    "function",
    "variable",
    "algorithm",
    "terminal",
    "rocket",
    "puzzle",
    "guitar",
]

MAX_WRONG = 6

HANGMAN_STAGES = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """,
]


def play_round():
    """Run a single game of Hangman. Returns when the player wins or loses."""
    secret = random.choice(WORDS)
    guessed = set()
    wrong = 0

    while True:
        print(HANGMAN_STAGES[wrong])

        display = " ".join(c if c in guessed else "_" for c in secret)
        print(f"Word: {display}")
        print(f"Guessed letters: {', '.join(sorted(guessed)) or '(none)'}")
        print(f"Guesses remaining: {MAX_WRONG - wrong}\n")

        # Win check.
        if all(letter in guessed for letter in secret):
            print(f"You won! The word was '{secret}'.\n")
            return

        # Loss check.
        if wrong >= MAX_WRONG:
            print(f"Game over! The word was '{secret}'.\n")
            return

        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter (a-z).\n")
            continue

        if guess in guessed:
            print(f"You already guessed '{guess}'. Try a different letter.\n")
            continue

        guessed.add(guess)
        if guess in secret:
            print(f"Good guess! '{guess}' is in the word.\n")
        else:
            wrong += 1
            print(f"Sorry, '{guess}' is not in the word.\n")


def main():
    print("Welcome to Hangman!")
    while True:
        play_round()
        again = input("Play again? (y/n): ").strip().lower()
        if not again.startswith("y"):
            print("Thanks for playing. Goodbye!")
            break
        print()


if __name__ == "__main__":
    main()
