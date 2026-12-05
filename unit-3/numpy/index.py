"""Examples of NumPy arrays, shapes, math, broadcasting, and copying."""

import numpy as np


def main():
    """Run this lesson's examples when the file is executed directly."""
    array = np.array([10, 20, 30])  # array() creates a NumPy array.
    print(array)

    plain_list = [1, 2, 3]
    print(plain_list * 2)  # List multiplication repeats items.
    print(np.array(plain_list) * 2)  # Array multiplication changes each item.

    float_array = np.array([1, 2, 3], dtype=np.float64)
    print(float_array)
    print(float_array.dtype)  # dtype reports the element type.

    matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]], dtype=np.int32)
    print(matrix.ndim)  # ndim counts dimensions.
    print(matrix.shape)  # shape gives the size of each dimension.
    print(matrix.size)  # size counts all elements.
    print(matrix.dtype)  # dtype reports element type.
    print(matrix.itemsize)  # itemsize gives bytes per element.
    print(matrix.nbytes)  # nbytes gives total bytes.

    print(np.zeros(3))  # zeros() creates an array filled with zero.
    print(np.reshape(np.array([1, 2, 3, 4, 5, 6]), (2, 3)))  # reshape() changes the shape without changing the number of elements.
    print(np.ones(3))  # ones() creates an array filled with one.
    print(np.full(3, 5))  # full() fills an array with a chosen value.
    print(np.arange(1, 10, 2))  # arange() creates a stepped range.
    print(np.linspace(0, 10, 5))  # linspace() creates evenly spaced values.

    left = np.array([1, 2])
    right = np.array([3, 4])
    print(np.concatenate((left, right)))  # concatenate() joins arrays.
    print(np.split(np.array([1, 2, 3, 4]), 2))  # split() divides an array.

    # Broadcasting applies 10 to every compatible array item.
    array = np.array([1, 2, 3])
    print(array + 10)

    array = np.array([1, 4, 9, 16])
    print(np.sqrt(array))  # sqrt() calculates square roots.
    print(np.sin(array))  # sin() calculates sine, treating inputs as radians.
    print(np.cos(array))  # cos() calculates cosine, treating inputs as radians.

    array = np.array([10, 20, 30, 40, 50])
    print(np.mean(array))  # mean() calculates the average.
    print(np.median(array))  # median() finds the middle value.

    array = np.array([1, 2, 3])
    view = array.view()  # view() shares data: changing the view also changes the original.
    copy = array.copy()  # copy() creates independent data that changes to the view cannot affect.
    view[0] = 100
    print(array)
    print(copy)

    unsorted = np.array([1, 3, 2, 4, 7, 6, 5])
    print(np.sort(unsorted))  # sort() returns sorted values.
    print(np.where(unsorted == 2))  # where() finds positions matching a condition.

    array = np.array([1, 2, 2, 3, 3, 3])
    print(np.unique(array, return_counts=True))  # unique() returns values and counts.
    print(type(array))


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
