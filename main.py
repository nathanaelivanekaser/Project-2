import random
import time

DIGITS_COUNT = 4
SEPARATOR = "-" * 47


def print_intro() -> None:
    """Prints the introductory text of the game."""
    print("Hi there!")
    print(SEPARATOR)
    print(f"I've generated a random {DIGITS_COUNT} digit number for you.")
    print("Let's play a bulls and cows game.")
    print(SEPARATOR)
    print("Enter a number:")
    print(SEPARATOR)


def generate_secret() -> str:
    """Generates a random secret number with unique digits and no leading zero."""
    digits = list("0123456789")
    first_digit = random.choice(digits[1:])
    digits.remove(first_digit)
    secret = first_digit + "".join(random.sample(digits, DIGITS_COUNT - 1))
    return secret


def validate_guess(guess: str) -> tuple[bool, str]:
    """Validates user's guess and returns validity status and message."""
    if not guess.isdigit():
        return False, "Input must contain digits only."
    if len(guess) != DIGITS_COUNT:
        return False, f"Number must be {DIGITS_COUNT} digits long."
    if guess.startswith("0"):
        return False, "Number must not start with zero."
    if len(set(guess)) != DIGITS_COUNT:
        return False, "Digits must be unique."
    return True, ""


def count_bulls_and_cows(secret: str, guess: str) -> tuple[int, int]:
    """Counts bulls and cows for a given guess."""
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(
        g in secret and g != secret[i]
        for i, g in enumerate(guess)
    )
    return bulls, cows


def pluralize(count: int, word: str) -> str:
    """Returns correctly pluralized word."""
    return f"{count} {word}" if count == 1 else f"{count} {word}s"


def play_game() -> None:
    """Runs the main game loop."""
    secret = generate_secret()
    guesses = 0
    start_time = time.time()

    while True:
        guess = input(">>> ").strip()
        is_valid, message = validate_guess(guess)

        if not is_valid:
            print(message)
            print(SEPARATOR)
            continue

        guesses += 1
        bulls, cows = count_bulls_and_cows(secret, guess)

        if bulls == DIGITS_COUNT:
            elapsed = int(time.time() - start_time)
            print(f"Correct, you've guessed the right number")
            print(f"in {guesses} guesses!")
            print(SEPARATOR)
            print("That's amazing!")
            print(f"You solved it in {elapsed} seconds.")
            break

        print(
            f"{pluralize(bulls, 'bull')}, "
            f"{pluralize(cows, 'cow')}"
        )
        print(SEPARATOR)


def main() -> None:
    """Entry point of the program."""
    print_intro()
    play_game()


if __name__ == "__main__":
    main()