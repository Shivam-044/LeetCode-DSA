# 977. Squares of a Sorted Array

**Difficulty:** Easy  
**Topics:** Array · Sorting · Two Pointers  
**Approach:** Transform → Sort → Return

### 🎯 Problem Statement

Given an integer array `nums` sorted in non-decreasing order, return an array containing the square of each number, also sorted in non-decreasing order.

### ⚙️ Implementation Strategy

Both solutions follow a straightforward two-stage transformation:

1. **Square:** Iterate through the array and replace each element with its square.
2. **Sort:** Sort the transformed array in ascending order.
3. **Return:** Return the resulting sorted array.

**Python:** Uses `nums.sort()` for in-place sorting.

**Java:** Uses `Arrays.sort()` for ascending-order sorting.

### 📊 Complexity Analysis

Let `n` be the length of the array.

| Metric | Python | Java |
|---|---|---|
| Squaring | `O(n)` | `O(n)` |
| Sorting | `O(n log n)` | `O(n log n)` |
| Overall Time | `O(n log n)` | `O(n log n)` |

**Space:** Sorting space is implementation-dependent; the array itself is modified in-place.

### 🧠 Key Insight

Squaring negative numbers changes their relative ordering. For example:

`[-7, -3, 2, 5]` → `[49, 9, 4, 25]`

Therefore, sorting after squaring is necessary in this approach.

### 💡 Optimization Note

An alternative is the **Two-Pointer Technique**: compare the absolute values at both ends and fill a result array from right to left.

This achieves `O(n)` time, improving upon the sorting-based `O(n log n)` approach.

---

*Engineering Focus: Array Transformation · Sorting · Algorithmic Optimization*