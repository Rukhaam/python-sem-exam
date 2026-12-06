"""Create NumPy arrays and use them for numerical calculations.

Definitions
    An ndarray is a multidimensional array whose elements share a data type
    (dtype). Shape gives the length of each axis. Broadcasting lets NumPy
    combine arrays with compatible shapes, including a scalar and an array.
    A view shares the original data buffer, and a copy has its own buffer.

Use cases
    Apply a calculation to many measurements, reshape flat data into a grid,
    or summarize a numeric dataset.
"""

import numpy as np


def main():
    """Demonstrate array creation, shape changes, calculations, views, and searches."""
    array = np.array([10, 20, 30])  # array() creates a NumPy array.
    print(array)

    plain_list = [1, 2, 3]
    print(plain_list * 2)  # List multiplication repeats items.
    print(np.array(plain_list) * 2)  # The result contains each original value doubled.

    float_array = np.array([1, 2, 3], dtype=np.float64)
    print(float_array)
    print(float_array.dtype)  # dtype reports the element type.

    matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]], dtype=np.int32)
    print(matrix.ndim)  # ndim counts dimensions.
    print(matrix.shape)  # shape gives the size of each dimension.
    print(matrix.size)  # size counts all elements.
    print(matrix.dtype)  # dtype reports element type.
    print(matrix.itemsize)  # itemsize gives bytes per element.
    print(matrix.nbytes)  # nbytes is the number of elements times bytes per element.

    print(np.zeros(3))  # zeros() creates an array filled with zero.
    # Arrange the same six elements as two rows of three.
    print(np.reshape(np.array([1, 2, 3, 4, 5, 6]), (2, 3)))
    print(np.ones(3))  # ones() creates an array filled with one.
    print(np.full(3, 5))  # full() fills an array with a chosen value.
    print(np.arange(1, 10, 2))  # arange() creates a stepped range.
    print(np.linspace(0, 10, 5))  # Five evenly spaced values, including both ends.

    left = np.array([1, 2])
    right = np.array([3, 4])
    print(np.concatenate((left, right)))  # concatenate() joins arrays.
    print(np.split(np.array([1, 2, 3, 4]), 2))  # split() divides an array.

    # Broadcasting lets one scalar supply the addend for every element.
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
    view = array.view()
    copy = array.copy()
    # The original array sees the edit through its view. The copy keeps its own data.
    view[0] = 100
    print(array)
    print(copy)

    unsorted = np.array([1, 3, 2, 4, 7, 6, 5])
    print(np.sort(unsorted))  # sort() returns sorted values.
    print(np.where(unsorted == 2))  # Returns a tuple of index arrays, one per dimension.

    array = np.array([1, 2, 2, 3, 3, 3])
    print(np.unique(array, return_counts=True))  # Returns distinct values and their counts.
    print(type(array))


if __name__ == "__main__":
    main()
