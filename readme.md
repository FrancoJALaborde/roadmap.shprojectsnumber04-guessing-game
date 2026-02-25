# Number Guessing Game

Project url: https://roadmap.sh/projects/number-guessing-game

A simple CLI-based number guessing game in Python. The computer randomly selects a number between 1 and 100, and the user must guess it within a limited number of attempts, depending on the chosen difficulty level.

## Features

- Random number selection between 1 and 100
- Three difficulty levels: Easy (10 chances), Medium (5 chances), Hard (3 chances)
- Hints after each guess
- Timer to track how long it takes to guess the number
- High score tracking per difficulty level
- Option to play multiple rounds

## How to Run

1. **Clone or download this repository.**
2. **Make sure you have Python 3 installed.**
3. **Open a terminal or command prompt and navigate to the project directory.**
4. **Run the game:**

```bash
   python game/number_guessing_game.py
```
## How to Play

1. **When the game starts, select a difficulty level by entering 1, 2, or 3.**
2. **Enter your guesses when prompted.**
3. **The game will tell you if the number is higher or lower than your guess, and provide a hint.**
4. **Try to guess the number within the allowed number of attempts.**
5. **After each round, you can choose to play again or exit.**

## Running the Tests

This project uses Python's built-in unittest framework.

**To run the tests, execute:**

```bash
   python -m unittest tests/test_number_guessing_game.py
```

## Project Structure

game/number_guessing_game.py
tests/test_number_guessing_game.py
README.md

## Example Output
```
Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
Please select the difficulty level:
1. Easy (10 chances)
2. Medium (5 chances)
3. Hard (3 chances)

Enter your choice: 2
Great! You have selected the Medium difficulty level.
Let's start the game!
Enter your guess: 50
Incorrect! The number is less than 50.
You're close!
...
Congratulations! You guessed the correct number in 4 attempts and 12.34 seconds.
High Scores: {'Medium': 4}
Do you want to play again? (y/n):
```
