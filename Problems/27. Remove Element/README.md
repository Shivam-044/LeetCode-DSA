# LeetCode 27 – Remove Element

## Problem Description

**LeetCode Problem:** [27. Remove Element](https://leetcode.com/problems/remove-element/)  
**Difficulty:** Easy  
**Topics:** Array, Two Pointers

Given an integer array `nums` and an integer `val`, remove all occurrences of `val` in-place.

The relative order of the remaining elements may be changed.

Return the number of elements in `nums` that are not equal to `val`.

The first `k` elements of the modified array should contain the elements that are not equal to `val`. The remaining elements are not important.

## Examples

**Example 1:**
```text
Input:  nums = [3,2,2,3], val = 3
Output: 2

Modified Array: [2,2,_,_]

Explanation:
The value 3 appears twice.
After removing all occurrences of 3,
the remaining elements are [2,2].
Therefore, k = 2.
```

**Example 2:**
```text
Input:  nums = [0,1,2,2,3,0,4,2], val = 2
Output: 5

Modified Array: [0,1,3,0,4,_,_,_]

Explanation:
The value 2 appears three times.
After removing all occurrences of 2,
the remaining elements are [0,1,3,0,4].
Therefore, k = 5.
```

## Approach: Two Pointers

The solution uses two pointers:

- `i`: Iterates through the original array.
- `k`: Tracks the position where the next valid element should be placed.

**Algorithm:**

1. Initialize `k = 0`.
2. Traverse the entire array using pointer `i`.
3. Check whether the current element `nums[i]` is different from `val`.
4. If it is different:
   - Copy `nums[i]` to `nums[k]`.
   - Increment `k`.
5. If the current element equals `val`, skip it.
6. Return `k` as the count of elements remaining after removal.

This approach modifies the original array without creating another array.

## Java Solution

```java
class Solution {
    public int removeElement(int[] nums, int val) {
        int k = 0;

        for (int i = 0; i < nums.length; i++) {
            if (nums[i] != val) {
                nums[k] = nums[i];
                k++;
            }
        }

        return k;
    }
}
```

## Python Solution

```python
class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        k = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1

        return k
```

## Dry Run

**Input:**
```text
nums = [0, 1, 2, 2, 3, 0, 4, 2]
val = 2
```

| Iteration | i | nums[i] | Condition | k | Modified Array |
|---|---:|---:|---|---:|---|
| 1 | 0 | 0 | Not equal | 1 | [0,1,2,2,3,0,4,2] |
| 2 | 1 | 1 | Not equal | 2 | [0,1,2,2,3,0,4,2] |
| 3 | 2 | 2 | Equal | 2 | [0,1,2,2,3,0,4,2] |
| 4 | 3 | 2 | Equal | 2 | [0,1,2,2,3,0,4,2] |
| 5 | 4 | 3 | Not equal | 3 | [0,1,3,2,3,0,4,2] |
| 6 | 5 | 0 | Not equal | 4 | [0,1,3,0,3,0,4,2] |
| 7 | 6 | 4 | Not equal | 5 | [0,1,3,0,4,0,4,2] |
| 8 | 7 | 2 | Equal | 5 | [0,1,3,0,4,0,4,2] |

**Final Result:**

```text
k = 5

First 5 elements = [0, 1, 3, 0, 4]
```

The elements after index `k - 1` do not matter.

## Complexity Analysis

Let `n` be the length of the input array.

| Complexity | Value | Explanation |
|---|---|---|
| Time Complexity | O(n) | Each array element is visited exactly once. |
| Space Complexity | O(1) | Only two integer variables are used. |

**Overall:**
- Time: O(n)
- Auxiliary Space: O(1)

## Edge Cases

| Input | val | Output (k) |
|---|---:|---:|
| `[3,2,2,3]` | 3 | 2 |
| `[0,1,2,2,3,0,4,2]` | 2 | 5 |
| `[1,1,1,1]` | 1 | 0 |
| `[1,2,3,4]` | 5 | 4 |
| `[5]` | 5 | 0 |
| `[5]` | 2 | 1 |

## Key Learnings

- Understanding the Two Pointers technique.
- In-place array modification.
- Removing unwanted elements without creating another array.
- Maintaining a separate index for valid elements.
- Optimizing space complexity to O(1).

## Final Takeaway

The Two Pointers technique allows us to remove unwanted elements efficiently by overwriting them with valid elements.

Instead of physically deleting elements or creating a new array, we maintain a pointer `k` that tracks the position of the next valid element.

**Core Concept:** Traverse, overwrite valid elements, increment the position pointer, and return the new length.