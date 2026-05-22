"""
File: test_bubble_sort.py
Author: Keona Truitt
Course: AD 325
Description:
Unit tests for the Bubble Sort algorithm.
"""

import unittest
from bubble_sort import bubble_sort, optimized_bubble_sort


class TestBubbleSort(unittest.TestCase):

    # -------- Normal Cases --------

    def test_random_list(self):
        numbers = [64, 34, 25, 12, 22, 11, 90]

        self.assertEqual(
            bubble_sort(numbers),
            [11, 12, 22, 25, 34, 64, 90]
        )

    def test_already_sorted_list(self):
        numbers = [1, 2, 3, 4, 5]

        self.assertEqual(
            bubble_sort(numbers),
            [1, 2, 3, 4, 5]
        )

    def test_descending_list(self):
        numbers = [5, 4, 3, 2, 1]

        self.assertEqual(
            bubble_sort(numbers),
            [1, 2, 3, 4, 5]
        )

    def test_all_same_values(self):
        numbers = [7, 7, 7, 7]

        self.assertEqual(
            bubble_sort(numbers),
            [7, 7, 7, 7]
        )

    # -------- Edge Cases --------

    def test_empty_list(self):

        self.assertEqual(
            bubble_sort([]),
            []
        )

    def test_single_element_list(self):

        self.assertEqual(
            bubble_sort([10]),
            [10]
        )

    # -------- Optimization Test --------

    def test_optimized_bubble_sort(self):
        numbers = [1, 2, 3, 4, 5]

        self.assertEqual(
            optimized_bubble_sort(numbers),
            [1, 2, 3, 4, 5]
        )


if __name__ == "__main__":
    unittest.main()
