"""
Number Guessing Game

A CLI-based game where the user tries to guess a randomly selected number
between 1 and 100 within a limited number of attempts, based on the chosen
difficulty level. The game provides hints, tracks high scores, and allows
multiple rounds.
"""

import random
import time
from typing import Dict, Optional


def get_hint(number: int, guess: int) -> str:
    """
    Returns a hint based on the proximity of the guess to the target number.

    Args:
        number (int): The target number to guess.
        guess (int): The user's current guess.

    Returns:
        str: A hint message indicating how close the guess is to the number.
    """
    if abs(number - guess) <= 5:
        return "You're very close!"
    elif abs(number - guess) <= 10:
        return "You're close!"
    else:
        return "You're far away!"


def select_difficulty() -> tuple[str, int]:
    """
    Prompts the user to select a difficulty level and returns the level name and allowed attempts.

    Returns:
        tuple[str, int]: The difficulty level name and the number of allowed attempts.
    """
    print("Please select the difficulty level:")
    print("1. Easy (10 chances)")
    print("2. Medium (5 chances)")
    print("3. Hard (3 chances)")

    choice = input("Enter your choice: ")
    if choice == '1':
        return "Easy", 10
    elif choice == '2':
        return "Medium", 5
    elif choice == '3':
        return "Hard", 3
    else:
        print("Invalid choice. Defaulting to Medium.")
        return "Medium", 5


def play_game(high_scores: Dict[str, int]) -> None:
    """
    Runs a single round of the number guessing game.

    Args:
        high_scores (Dict[str, int]): A dictionary to track high scores per difficulty level.
    """
    print("\nWelcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    level, chances = select_difficulty()
    print(f"Great! You have selected the {level} difficulty level.")
    number = random.randint(1, 100)
    attempts = 0
    start_time = time.time()

    while chances > 0:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        attempts += 1

        if guess == number:
            end_time = time.time()
            duration = round(end_time - start_time, 2)
            print(f"Congratulations! You guessed the correct number in {attempts} attempts and {duration} seconds.")
            if level not in high_scores or attempts < high_scores[level]:
                high_scores[level] = attempts
                print(f"New high score for {level}!")
            break
        elif guess < number:
            print(f"Incorrect! The number is greater than {guess}.")
        else:
            print(f"Incorrect! The number is less than {guess}.")

        print(get_hint(number, guess))
        chances -= 1

        if chances == 0 and guess != number:
            print(f"Sorry, you ran out of chances. The number was {number}.")


def main() -> None:
    """
    Main function to run the number guessing game, allowing multiple rounds and tracking high scores.
    """
    high_scores: Dict[str, int] = {}
    while True:
        play_game(high_scores)
        print("High Scores:", high_scores)
        again = input("Do you want to play again? (y/n): ")
        if again.lower() != 'y':
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
