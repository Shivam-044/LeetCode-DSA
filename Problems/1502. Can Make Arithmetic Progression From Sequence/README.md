# LeetCode 1502 – Can Make Arithmetic Progression From Sequence

## Problem Description

**LeetCode Problem:** [1502. Can Make Arithmetic Progression From Sequence](https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence/)  
**Difficulty:** Easy  
**Topics:** Array, Sorting

Given an array of numbers `arr`, return `true` if the array can be rearranged to form an arithmetic progression. Otherwise, return `false`.

An **arithmetic progression** is a sequence in which the difference between consecutive elements is always the same.

## Examples

**Example 1:**
```text
Input:  arr = [3,5,1]
Output: true

Explanation:
After rearranging: [1,3,5]

Common difference = 3 - 1 = 2
                     5 - 3 = 2

Both differences are equal.
```

**Example 2:**
```text
Input:  arr = [1,2,4]
Output: false

Explanation:
The differences are:
2 - 1 = 1
4 - 2 = 2

The differences are not equal.
```

## Approach: Sorting + Difference Comparison

The key observation is that an arithmetic progression has a constant difference between consecutive elements.

Since the original array can be rearranged, we first sort it in ascending order. Then we compare the differences between consecutive elements.

**Algorithm:**

1. Sort the array in ascending order.
2. Calculate the common difference using the first two elements:
   `diff = arr[1] - arr[0]`
3. Start traversing the array from index `2`.
4. Calculate the difference between the current element and the previous element.
5. If any difference is not equal to `diff`, return `false`.
6. If all differences are equal, return `true`.

## Java Solution

```java
import java.util.Arrays;

class Solution {
    public boolean canMakeArithmeticProgression(int[] arr) {
        Arrays.sort(arr);

        int diff = arr[1] - arr[0];

        for (int i = 2; i < arr.length; i++) {
            if (arr[i] - arr[i - 1] != diff) {
                return false;
            }
        }

        return true;
    }
}
```

## Python Solution

```python
class Solution(object):
    def canMakeArithmeticProgression(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        arr.sort()
        diff = arr[1] - arr[0]

        for i in range(2, len(arr)):
            if arr[i] - arr[i - 1] != diff:
                return False

        return True
```

## Dry Run

**Input:**
```text
arr = [3, 5, 1]
```

**Step 1: Sort the array**

```text
[1, 3, 5]
```

**Step 2: Calculate the common difference**

```text
diff = arr[1] - arr[0]
     = 3 - 1
     = 2
```

**Step 3: Compare consecutive differences**

| Iteration | Index | Calculation | Difference | Result |
|---|---:|---|---:|---|
| 1 | 2 | 5 - 3 | 2 | Match |

All consecutive differences are equal.

**Final Output:**
```text
true
```

## Complexity Analysis

Let `n` be the number of elements in the array.

| Operation | Time Complexity |
|---|---|
| Sorting | O(n log n) |
| Checking differences | O(n) |

**Overall Time Complexity:** O(n log n)

**Auxiliary Space Complexity:**
- Java: O(log n) for the sorting implementation's stack space.
- Python: O(n) in the worst case due to Timsort's temporary storage.

The difference-checking loop itself uses O(1) extra space.

## Edge Cases

| Input | Output | Explanation |
|---|---|---|
| `[3,5,1]` | `true` | Common difference = 2 |
| `[1,2,4]` | `false` | Differences are unequal |
| `[7,7,7]` | `true` | Common difference = 0 |
| `[-1,0,1]` | `true` | Common difference = 1 |
| `[1,3,5,7]` | `true` | Common difference = 2 |

## Key Learnings

- Sorting simplifies problems involving rearrangement.
- Understanding arithmetic progression and common differences.
- Comparing consecutive array elements.
- Early termination using `return false`.
- Combining sorting with linear traversal.

## Final Takeaway

Sorting transforms the problem into a simple comparison task.

Once the elements are arranged in ascending order, an arithmetic progression exists only when every consecutive difference is equal.

**Core Concept:** Sort the array, calculate the first difference, and verify all remaining differences.