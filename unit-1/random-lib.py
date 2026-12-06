"""Generate random-looking values and rearrange a list with random.

Definitions
    Pseudorandom values come from an algorithm and behave like random draws
    for simulations. randint() includes both bounds, and randrange() excludes
    its stop. choice() picks one item, and shuffle() rearranges a list in place.

Use cases
    Simulate dice rolls, choose a practice question, or randomize the order
    of an activity.
"""

import random


def main():
    """Draw sample floats and integers, then pick and shuffle list items."""
    print(random.random())  # Returns a float from 0.0 up to, but not including, 1.0.
    print(random.randint(1, 10))  # Returns a random integer, including both ends.
    print(random.randrange(1, 10))  # Returns an integer from 1 through 9.
    print(random.uniform(1, 5))  # Draws a float between the given bounds.

    numbers = [10, 20, 30, 40]

    print(random.choice(numbers))  # choice() selects one list item.

    random.shuffle(numbers)  # View the new order by printing the same list.
    print(numbers)


if __name__ == "__main__":
    main()
