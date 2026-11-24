# 2733. Neither Minimum nor Maximum

**Difficulty:** Easy  
**Topics:** Array · Sorting · Selection  
**Core Technique:** Median Selection

## 🎯 Problem Overview

Given an array of distinct integers `nums`, return any element that is neither the minimum nor the maximum value.

If no such element exists, return `-1`.

### Example

**Input:**
```text
nums = [3, 2, 1, 4]
```

**Output:**
```text
2
```

Other valid output: `3`.

## ⚙️ Solution Strategy

### 🐍 Python — Full Array Sorting

1. Check whether the array contains fewer than three elements. If so, return `-1`.
2. Sort the entire array in ascending order.
3. Return `nums[1]`, the second-smallest element.

**Key Concept:** The second-smallest element cannot be the minimum or maximum when all elements are distinct and at least three elements exist.

### ☕ Java — Partial Array Sorting

1. Check whether the array contains fewer than three elements.
2. Sort only the first three elements using `Arrays.sort(nums, 0, 3)`.
3. Return `nums[1]`, the median of those three elements.

**Key Concept:** The middle element among any three distinct elements cannot be the global minimum or maximum.

## ⏱️ Complexity Analysis

Let `n` represent the length of the input array.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n log n)` | `O(1)` |
| Auxiliary Space | `O(n)` | `O(1)` |

**Why?**
- Python sorts the entire array.
- Java sorts only three elements, so the work remains constant regardless of input size.
- Both approaches use the distinct-element constraint to guarantee a valid answer.

## 🧠 Concepts Strengthened

- Array Manipulation
- Sorting Techniques
- Median Selection
- Partial Sorting
- Algorithmic Optimization
- Time and Space Complexity

## 💡 Engineering Insight

**Sometimes, processing the entire dataset is unnecessary.**

Python sorts the complete array to identify the second-smallest element, whereas Java examines only three elements to find a valid candidate.

Both approaches produce a correct answer under the problem constraints, but Java demonstrates an important optimization principle:

**Identify the minimum amount of data required to solve the problem.**

---

*Practice Focus: Sorting, order statistics, and reducing unnecessary computational work.*