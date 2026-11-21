# 485. Max Consecutive Ones

**Difficulty:** Easy  
**Topics:** Array · Counting · Iteration  
**Core Technique:** Single-Pass Traversal

## 🎯 Problem Overview

Given a binary array `nums`, return the maximum number of consecutive `1`s in the array.

A consecutive sequence is interrupted whenever a `0` appears.

### Example

**Input:**
```text
nums = [1,1,0,1,1,1]
```

**Output:**
```text
3
```

**Explanation:** The longest consecutive sequence of `1`s is `[1,1,1]`, which has a length of `3`.

## ⚙️ Solution Strategy

Both implementations use a **Single-Pass Counting Approach** to track the current sequence and maximum sequence length.

### 🐍 Python — Consecutive Count Tracking

1. Initialize `current_count` and `max_count` to `0`.
2. Traverse the array element by element.
3. If the current element is `1`, increment `current_count`.
4. Update `max_count` whenever a longer sequence is found.
5. If the element is `0`, reset `current_count` to `0`.
6. Return `max_count` after traversal.

**Key Concept:** Running Counter + Maximum Tracking.

### ☕ Java — Single-Pass Iteration

1. Initialize `currentCount` and `maxCount` to `0`.
2. Iterate through the array using an enhanced `for` loop.
3. Increment `currentCount` when the current element is `1`.
4. Compare it with `maxCount` and update when necessary.
5. Reset `currentCount` whenever a `0` is encountered.
6. Return the maximum consecutive count.

**Key Concept:** Sequential Traversal + Conditional Reset.

## ⏱️ Complexity Analysis

Let `n` represent the number of elements in the input array.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n)` | `O(n)` |
| Auxiliary Space | `O(1)` | `O(1)` |

**Why?**
- Every array element is visited exactly once.
- Only two integer variables are maintained.
- No additional arrays, collections, or nested loops are required.

## 🧪 Edge Cases Considered

- Empty array
- Array containing only `0`s
- Array containing only `1`s
- Single-element array
- Alternating `0`s and `1`s
- Consecutive sequences at the beginning or end
- Multiple sequences of equal maximum length

## 🧠 Concepts Strengthened

- Array Traversal
- Consecutive Element Counting
- Running Maximum
- Conditional State Reset
- Single-Pass Algorithms
- Constant Auxiliary Space

## 💡 Engineering Insight

**Not every array problem requires a complex data structure.**

By maintaining only the current sequence length and the maximum observed length, the algorithm solves the problem in one traversal with constant extra space.

The important pattern is:

**Count → Compare → Reset → Repeat**

This approach is widely reusable in problems involving consecutive elements, streak tracking, and continuous segments.

---

*Practice Focus: Single-pass algorithms, running counters, and efficient state management.*