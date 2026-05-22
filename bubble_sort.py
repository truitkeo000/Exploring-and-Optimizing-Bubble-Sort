"""
File: bubble_sort.py
Author: Keona Truitt
Course: AD 325
Description:
This program implements the Bubble Sort algorithm.
The program sorts a list of integers in ascending order.
"""


def bubble_sort(numbers):
    # Get the length of the list
    n = len(numbers)

    # Loop through the list multiple times
    for i in range(n):

        # Compare adjacent elements
        for j in range(0, n - i - 1):

            # Swap if values are out of order
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

    return numbers


def optimized_bubble_sort(numbers):
    # Get the length of the list
    n = len(numbers)

    # Loop through the list
    for i in range(n):

        # Track whether swaps occur
        swapped = False

        # Compare adjacent values
        for j in range(0, n - i - 1):

            # Swap values if needed
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        # Stop early if already sorted
        if not swapped:
            break

    return numbers


# Example usage
if __name__ == "__main__":

    random_numbers = [64, 34, 25, 12, 22, 11, 90]

    print("Original List:")
    print(random_numbers)

    sorted_numbers = bubble_sort(random_numbers.copy())

    print("\nBasic Bubble Sort:")
    print(sorted_numbers)

    optimized_numbers = optimized_bubble_sort(random_numbers.copy())

    print("\nOptimized Bubble Sort:")
    print(optimized_numbers)
