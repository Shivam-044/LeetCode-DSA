# 26. Remove Duplicates from Sorted Array

**Difficulty:** Easy  
**Topics:** Array · Two Pointers · In-Place Algorithms  
**Core Technique:** Slow & Fast Pointer

## 🎯 Problem Overview

Given an integer array `nums` sorted in non-decreasing order, remove the duplicates in-place so that each unique element appears only once.

Return the number of unique elements `k`.

The first `k` positions of the array must contain the unique elements in their original relative order.

**Important:** The array must be modified in-place without allocating another array.

### Example

**Input:**
```text
nums = [1,1,2]
```

**Output:**
```text
k = 2
nums = [1,2,_]
```

The elements beyond the first `k` positions do not matter.

## ⚙️ Solution Strategy

Both implementations use the **Two-Pointer Technique** to eliminate duplicates without creating an additional array.

### 🐍 Python — In-Place Unique Element Tracking

1. Handle the empty array by returning `0`.
2. Initialize a pointer `c = 1` to track the next position for a unique element.
3. Traverse the array starting from index `1`.
4. Compare the current element with the previous element.
5. If they differ, copy the current element to `nums[c]`.
6. Increment `c` to advance the unique-element position.
7. Return `c` as the number of unique elements.

**Key Concept:** Fast Pointer + Unique Element Position Tracking.

### ☕ Java — Two-Pointer Traversal

1. Check whether the array is empty.
2. Initialize `j = 1` to represent the next available position for a unique element.
3. Iterate through the array using pointer `i`.
4. Compare `nums[i]` with `nums[i - 1]`.
5. When a new unique element is found, place it at `nums[j]`.
6. Increment `j` and continue traversal.
7. Return `j` as the final count of unique elements.

**Key Concept:** Sequential Traversal + In-Place Overwriting.

## ⏱️ Complexity Analysis

Let `n` represent the length of the input array.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n)` | `O(n)` |
| Auxiliary Space | `O(1)` | `O(1)` |

**Why?**
- Every element is examined exactly once.
- Unique elements are stored directly in the original array.
- Only one additional pointer variable is required.
- No extra arrays, sets, or collections are created.

## 🧪 Edge Cases Considered

- Empty array
- Array containing a single element
- Array containing only duplicate elements
- Array containing only unique elements
- Multiple consecutive duplicate elements
- Negative and positive integers

## 🧠 Concepts Strengthened

- Two-Pointer Technique
- Sorted Array Traversal
- In-Place Array Modification
- Duplicate Detection
- Element Overwriting
- Constant Auxiliary Space

## 💡 Engineering Insight

**A sorted array provides an advantage: duplicates are adjacent.**

Instead of maintaining a separate data structure to track previously encountered elements, the algorithm compares each element with its immediate predecessor.

The slow pointer maintains the position for the next unique element, while the fast pointer explores the remaining array.

**Core Principle:** Use the properties of the input data to eliminate unnecessary memory and computational overhead.

---

*Practice Focus: Mastering the Two-Pointer Pattern and in-place array modification.*

