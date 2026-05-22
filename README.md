# Bubble Sort

## Overview

In this project, I created a Python program that implements the Bubble Sort algorithm.

The program sorts a list of integers in ascending order by repeatedly comparing adjacent values and swapping them when they are in the wrong order.

I also created an optimized version of Bubble Sort that detects when the list is already sorted, allowing the algorithm to stop early and improve performance in best-case scenarios.

In addition, I created unit tests to verify the algorithm works correctly for normal cases and edge cases.

---

## Problem

The goal of this assignment was to:

- Implement the Bubble Sort algorithm in Python
- Sort a list of integers in ascending order
- Test the algorithm with multiple test cases
- Create an optimized version of Bubble Sort
- Compare the optimized version against the regular version
- Analyze the time and space complexity
- Discuss the stability of Bubble Sort

---

## Approach

The Bubble Sort algorithm works by repeatedly moving through the list and comparing adjacent elements.

If two adjacent values are in the wrong order, they are swapped.

After each pass through the list, the largest unsorted value “bubbles up” to its correct position at the end of the list.

This process repeats until the entire list is sorted.

The optimized version improves efficiency by tracking whether any swaps occurred during a pass.

If no swaps occur, the algorithm knows the list is already sorted and stops early.

---

## Code Structure

The project contains two files:

### `bubble_sort.py`

- Contains the Bubble Sort implementation
- Includes both the regular and optimized versions

### `test_bubble_sort.py`

- Contains unit tests using Python’s unittest framework

---

## How to Run the Program

To run the program, use:

```bash
python3 bubble_sort.py
```

### Example Output

```text
Original List:
[64, 34, 25, 12, 22, 11, 90]

Basic Bubble Sort:
[11, 12, 22, 25, 34, 64, 90]

Optimized Bubble Sort:
[11, 12, 22, 25, 34, 64, 90]
```

---

## How to Run the Tests

To run the unit tests, use:

```bash
python3 test_bubble_sort.py
```

### Example Output

```text
.......
----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
```

This output shows that all seven test cases passed successfully.

---

## Test Cases

I used Python’s unittest framework to test the program.

### Normal Cases

- Random list of integers
- Already sorted list
- Reverse sorted list
- List with identical values

### Edge Cases

- Empty list
- Single element list

### Optimization Test

- Optimized Bubble Sort on an already sorted list

---

# Test Cases and Results

## Random List

### Description

- Tests an unsorted list of integers in random order.

### Expected Result

- The list should be sorted in ascending order.

### Actual Result

- Passed

---

## Already Sorted List

### Description

- Tests a list that is already sorted in ascending order.

### Expected Result

- The list should remain unchanged.

### Actual Result

- Passed

---

## Reverse Sorted List

### Description

- Tests a list sorted in descending order.

### Expected Result

- The list should be rearranged into ascending order.

### Actual Result

- Passed

---

## All Identical Values

### Description

- Tests a list where all values are the same.

### Expected Result

- The list should remain unchanged.

### Actual Result

- Passed

---

## Empty List

### Description

- Tests an empty list.

### Expected Result

- The function should return an empty list without errors.

### Actual Result

- Passed

---

## Single Element List

### Description

- Tests a list with only one value.

### Expected Result

- The same single-element list should be returned.

### Actual Result

- Passed

---

## Optimized Bubble Sort

### Description

- Tests the optimized version of Bubble Sort on an already sorted list.

### Expected Result

- The algorithm should detect the list is already sorted and stop early.

### Actual Result

- Passed

---

# Detailed Test Results

## Random List

### Input

```python
[64, 34, 25, 12, 22, 11, 90]
```

### Expected Output

```python
[11, 12, 22, 25, 34, 64, 90]
```

### Result

- Passed

---

## Already Sorted List

### Input

```python
[1, 2, 3, 4, 5]
```

### Expected Output

```python
[1, 2, 3, 4, 5]
```

### Result

- Passed

---

## Reverse Sorted List

### Input

```python
[5, 4, 3, 2, 1]
```

### Expected Output

```python
[1, 2, 3, 4, 5]
```

### Result

- Passed

---

## All Identical Values

### Input

```python
[7, 7, 7, 7]
```

### Expected Output

```python
[7, 7, 7, 7]
```

### Result

- Passed

---

## Empty List

### Input

```python
[]
```

### Expected Output

```python
[]
```

### Result

- Passed

---

## Single Element List

### Input

```python
[10]
```

### Expected Output

```python
[10]
```

### Result

- Passed

---

## Optimized Bubble Sort

### Input

```python
[1, 2, 3, 4, 5]
```

### Expected Output

```python
[1, 2, 3, 4, 5]
```

### Result

- Passed

---

# Test Results

All test cases passed successfully.

## Example Basic Bubble Sort

### Input

```python
[64, 34, 25, 12, 22, 11, 90]
```

### Output

```python
[11, 12, 22, 25, 34, 64, 90]
```

---

## Example Optimized Bubble Sort

### Input

```python
[1, 2, 3, 4, 5]
```

### Output

```python
[1, 2, 3, 4, 5]
```

---

# Time and Space Complexity

## Time Complexity: O(n²)

Bubble Sort uses nested loops.

The outer loop controls the number of passes through the list.

The inner loop compares adjacent values and swaps them if needed.

In the average case and worst case, Bubble Sort performs many comparisons and swaps, resulting in a time complexity of O(n²).

---

## Optimized Best Case: O(n)

The optimized version improves performance when the list is already sorted.

If no swaps occur during a pass, the algorithm stops early.

This allows the best-case time complexity to improve from O(n²) to O(n).

---

## Space Complexity: O(1)

Bubble Sort is considered an in-place sorting algorithm because it only uses a small amount of extra memory for temporary variables during swaps.

The algorithm sorts the original list directly instead of creating a new list.

Because the amount of extra memory does not increase with the size of the input, the space complexity is O(1).

---

# Stability Analysis

Bubble Sort is considered a stable sorting algorithm.

Equal values maintain their original order because the algorithm only swaps elements when one value is greater than the next value.

If two values are equal, they are not swapped.

Because of this behavior, duplicate values remain in the same relative order after sorting.

---

# Optimization Discussion

I created an optimized version of Bubble Sort that checks whether any swaps occurred during a pass through the list.

If no swaps occur, the algorithm knows the list is already sorted and stops early.

This optimization significantly improves performance for already sorted lists because unnecessary passes are avoided.

The optimized version produces the same correct output while reducing extra comparisons in best-case scenarios.

---

# Notes

This assignment helped me practice:

- nested loops
- sorting algorithms
- swapping values
- unit testing
- algorithm optimization
- analyzing algorithm efficiency
- working with edge cases

I also learned more about how Bubble Sort works internally and how simple optimizations can improve algorithm performance.
