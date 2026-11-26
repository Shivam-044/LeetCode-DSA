# LeetCode 66 – Plus One

## Problem Description

**LeetCode Problem:** [66. Plus One](https://leetcode.com/problems/plus-one/)  
**Difficulty:** Easy  
**Topics:** Array, Math

Given a large integer represented as an array of digits, increment the integer by one and return the resulting array of digits.

The digits are stored such that the most significant digit is at the beginning of the array, and each element contains a single digit.

## Examples

**Example 1:**
```text
Input:  digits = [1,2,3]
Output: [1,2,4]

Explanation: The array represents 123.
             123 + 1 = 124.
```

**Example 2:**
```text
Input:  digits = [4,3,2,1]
Output: [4,3,2,2]

Explanation: The array represents 4321.
             4321 + 1 = 4322.
```

**Example 3:**
```text
Input:  digits = [9]
Output: [1,0]

Explanation: The array represents 9.
             9 + 1 = 10.
```

## Approach: Right-to-Left Traversal

The key idea is to simulate how we add one to a number manually.

1. Start traversing the array from the last digit.
2. If the current digit is less than `9`, increment it by one and return the array.
3. If the current digit is `9`, change it to `0` and continue to the previous digit.
4. If all digits are `9`, create a new array with one extra position, set the first element to `1`, and return it.

This approach handles carry propagation without converting the digit array into an integer.

## Java Solution

```java
class Solution {
    public int[] plusOne(int[] digits) {
        for (int i = digits.length - 1; i >= 0; i--) {
            if (digits[i] < 9) {
                digits[i]++;
                return digits;
            }

            digits[i] = 0;
        }

        int[] result = new int[digits.length + 1];
        result[0] = 1;

        return result;
    }
}
```

## Python Solution

```python
class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits

            digits[i] = 0

        return [1] + digits
```

## Dry Run

**Input:** `digits = [1, 2, 9]`

| Iteration | Index | Current Digit | Operation | Array |
|---|---:|---:|---|---|
| 1 | 2 | 9 | Change to 0 | `[1, 2, 0]` |
| 2 | 1 | 2 | Increment to 3 | `[1, 3, 0]` |

**Output:** `[1, 3, 0]`

The algorithm stops as soon as it finds a digit smaller than `9`, because no further carry is required.

## Complexity Analysis

Let `n` be the number of digits in the input array.

| Complexity | Value | Explanation |
|---|---|---|
| Time | O(n) | In the worst case, every digit is visited. |
| Space (Java) | O(1) auxiliary | Only constant extra space unless a new array is required. |
| Space (Python) | O(1) auxiliary | The existing list is modified; the all-9 case creates a new list of size n + 1. |

## Key Learnings

- Array traversal from right to left.
- Carry propagation in arithmetic operations.
- In-place array modification.
- Handling boundary cases such as `[9]` and `[9, 9, 9]`.
- Avoiding unnecessary integer conversion for large numbers.

## Edge Cases

| Input | Output |
|---|---|
| `[1, 2, 3]` | `[1, 2, 4]` |
| `[1, 2, 9]` | `[1, 3, 0]` |
| `[9]` | `[1, 0]` |
| `[9, 9]` | `[1, 0, 0]` |
| `[0]` | `[1]` |

## Final Takeaway

The most efficient solution is to traverse the array from right to left, handle the carry directly, and stop as soon as a digit can be incremented without generating another carry.

**One important observation:** You do not need to process the entire array in normal cases. The algorithm terminates as soon as it encounters a digit smaller than `9`.