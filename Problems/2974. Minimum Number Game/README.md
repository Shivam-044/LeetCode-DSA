# LeetCode 2974 – Minimum Number Game

## Problem Description

**LeetCode Problem:** [2974. Minimum Number Game](https://leetcode.com/problems/minimum-number-game/)  
**Difficulty:** Easy  
**Topics:** Array, Sorting, Simulation

Alice and Bob are playing a number game.

Given an integer array `nums`:

1. Alice and Bob take turns, with Alice playing first.
2. In each turn, Alice removes the smallest number from `nums`, and Bob removes the next smallest number.
3. Bob adds his removed number to the beginning of the result array.
4. Alice adds her removed number immediately after Bob's number.
5. They repeat until no numbers remain.

Return the resulting array.

## Examples

**Example 1:**
```text
Input:  nums = [5,4,2,3]
Output: [3,2,5,4]

Explanation:
Sorted array = [2,3,4,5]

First round:
Alice removes 2.
Bob removes 3.
Result = [3,2]

Second round:
Alice removes 4.
Bob removes 5.
Result = [3,2,5,4]
```

**Example 2:**
```text
Input:  nums = [2,5]
Output: [5,2]

Explanation:
Alice removes 2.
Bob removes 5.
Result = [5,2]
```

## Approach: Sorting + Pair Swapping

The key observation is that Alice and Bob always remove the two smallest available numbers.

Instead of simulating the game using separate arrays or repeatedly searching for the minimum elements, we can solve it efficiently using sorting and swapping.

**Algorithm:**

1. Sort the given array in ascending order.
2. Traverse the sorted array two elements at a time.
3. Swap every adjacent pair of elements.
4. Return the modified array.

After sorting, each pair contains the two smallest remaining elements. Swapping them puts Bob's number before Alice's number, exactly as required by the problem.

## Python Solution

```python
class Solution(object):
    def numberGame(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        nums.sort()
        n = len(nums)

        for i in range(0, n, 2):
            nums[i], nums[i + 1] = nums[i + 1], nums[i]

        return nums
```

## Java Solution

```java
import java.util.Arrays;

class Solution {
    public int[] numberGame(int[] nums) {
        Arrays.sort(nums);

        for (int i = 0; i < nums.length; i += 2) {
            int temp = nums[i];
            nums[i] = nums[i + 1];
            nums[i + 1] = temp;
        }

        return nums;
    }
}
```

## Dry Run

**Input:** `nums = [5, 4, 2, 3]`

**Step 1: Sort the array**

```text
[2, 3, 4, 5]
```

**Step 2: Swap adjacent pairs**

| Iteration | Index Pair | Before Swap | After Swap |
|---|---|---|---|
| 1 | (0, 1) | [2, 3] | [3, 2] |
| 2 | (2, 3) | [4, 5] | [5, 4] |

**Final Output:**

```text
[3, 2, 5, 4]
```

## Complexity Analysis

Let `n` be the number of elements in the input array.

| Operation | Time Complexity |
|---|---|
| Sorting | O(n log n) |
| Pair swapping | O(n) |
| Returning the array | O(1) |

**Overall Time Complexity:** O(n log n)

**Space Complexity:**
- Python: O(n) auxiliary space in the worst case due to Timsort.
- Java: O(log n) auxiliary stack space for primitive array sorting.

The swapping operation itself uses O(1) extra space.

## Edge Cases

| Input | Output |
|---|---|
| `[2, 5]` | `[5, 2]` |
| `[5, 4, 2, 3]` | `[3, 2, 5, 4]` |
| `[1, 2, 3, 4]` | `[2, 1, 4, 3]` |
| `[1, 1, 2, 2]` | `[1, 1, 2, 2]` |

## Key Learnings

- Sorting helps simplify problems involving repeated minimum-element selection.
- Adjacent pair swapping can simulate alternating operations.
- Python supports simultaneous variable swapping.
- Java uses a temporary variable for swapping.
- In-place array modification avoids creating another result array.

## Final Takeaway

The important observation is that the game does not require repeatedly finding the smallest two elements. Sorting once gives us the elements in the exact order needed.

By swapping every adjacent pair, we reproduce the game's result efficiently.

**Core Concept:** Sort first, then swap adjacent pairs.