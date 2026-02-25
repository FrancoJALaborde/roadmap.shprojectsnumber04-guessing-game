"""
Unit tests for the Number Guessing Game.
"""

import unittest
from game.number_guessing_game import get_hint


class TestNumberGuessingGame(unittest.TestCase):
    """
    Test cases for the get_hint function in the Number Guessing Game.
    """

    def test_get_hint_very_close(self) -> None:
        """Test that get_hint returns 'You're very close!' for guesses within 5 of the number."""
        self.assertEqual(get_hint(50, 46), "You're very close!")
        self.assertEqual(get_hint(50, 54), "You're very close!")
        self.assertEqual(get_hint(10, 15), "You're very close!")
        self.assertEqual(get_hint(100, 95), "You're very close!")

    def test_get_hint_close(self) -> None:
        """Test that get_hint returns 'You're close!' for guesses within 6-10 of the number."""
        self.assertEqual(get_hint(50, 41), "You're close!")
        self.assertEqual(get_hint(50, 59), "You're close!")
        self.assertEqual(get_hint(20, 29), "You're close!")
        self.assertEqual(get_hint(90, 80), "You're close!")

    def test_get_hint_far_away(self) -> None:
        """Test that get_hint returns 'You're far away!' for guesses more than 10 away from the number."""
        self.assertEqual(get_hint(50, 30), "You're far away!")
        self.assertEqual(get_hint(50, 80), "You're far away!")
        self.assertEqual(get_hint(10, 25), "You're far away!")
        self.assertEqual(get_hint(100, 50), "You're far away!")


if __name__ == '__main__':
    unittest.main()