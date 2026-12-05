"""Examples of common random-number functions."""

import random


def main():
    """Run this lesson's examples when the file is executed directly."""
    print(random.random())  # Returns a float from 0.0 up to, but not including, 1.0.
    print(random.randint(1, 10))  # Returns a random integer, including both ends.
    print(random.randrange(1, 10))  # Returns an integer from 1 through 9.
    print(random.uniform(1, 5))  # Returns a random decimal in the requested range.

    numbers = [10, 20, 30, 40]

    print(random.choice(numbers))  # choice() selects one list item.

    random.shuffle(numbers)  # shuffle() changes the order of the list in place.
    print(numbers)


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
