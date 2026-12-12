# 283. Move Zeroes

**Difficulty:** Easy  
**Topics:** Array · Two Pointers  
**Core Technique:** In-Place Array Modification & Element Compaction

---

## 01. Problem Overview

Given an integer array `nums`, move all `0`s to the end while maintaining the relative order of all non-zero elements.

The operation must be performed **in-place**, without creating another array.

### Example 1

**Input:**
```text
nums = [0,1,0,3,12]
```

**Output:**
```text
[1,3,12,0,0]
```

**Explanation:**

All non-zero elements are moved to the beginning while preserving their original order. Zeroes occupy the remaining positions.

### Example 2

**Input:**
```text
nums = [0]
```

**Output:**
```text
[0]
```

---

## 02. Algorithmic Approach

Both implementations use a **Two-Pointer Technique with In-Place Compaction**.

The algorithm separates non-zero elements from zeroes using a write pointer.

**Execution Logic:**

1. Initialize a pointer `a = 0` to track the next position for a non-zero element.
2. Traverse the entire array using pointer `i`.
3. Check whether the current element is non-zero.
4. If non-zero:
   - Copy it to position `a`.
   - Increment `a`.
5. After processing all elements, fill every remaining position from `a` to the end with `0`.

**Key Idea:** Compact all non-zero elements at the beginning of the array, then fill the remaining positions with zeroes.

---

## 03. Implementation Details

### 🐍 Python – In-Place Element Compaction

- Uses a write pointer to track valid positions.
- Iterates through the array once to collect non-zero elements.
- Overwrites elements in their correct positions.
- Uses a second loop to fill the remaining positions with zeroes.
- Modifies the original array without returning a new one.

### ☕ Java – Indexed Array Traversal

- Uses an integer pointer to maintain the next non-zero position.
- Traverses the array using a standard `for` loop.
- Copies non-zero elements into the beginning of the array.
- Fills the remaining positions with zeroes using a `while` loop.

Both implementations follow the same algorithmic strategy.

---

## 04. Execution Trace

**Input:**
```text
nums = [0,1,0,3,12]
```

### Phase 1: Move Non-Zero Elements

| Iteration | Current Element | Operation | Array |
|---|---:|---|---|
| 1 | 0 | Skip | [0,1,0,3,12] |
| 2 | 1 | Place at index 0 | [1,1,0,3,12] |
| 3 | 0 | Skip | [1,1,0,3,12] |
| 4 | 3 | Place at index 1 | [1,3,0,3,12] |
| 5 | 12 | Place at index 2 | [1,3,12,3,12] |

### Phase 2: Fill Remaining Positions

The write pointer is now at index `3`.

Replace all remaining elements with zeroes:

```text
[1,3,12,0,0]
```

**Final Output:**
```text
[1,3,12,0,0]
```

---

## 05. Complexity Analysis

Let `n` represent the length of the input array.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(1) | O(1) |

**Analysis:**

- The first traversal processes every array element exactly once.
- The second traversal fills the remaining positions with zeroes.
- Only a constant number of variables are used.
- No additional array or data structure is created.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---|
| `[0,1,0,3,12]` | `[1,3,12,0,0]` |
| `[0]` | `[0]` |
| `[1,2,3]` | `[1,2,3]` |
| `[0,0,0]` | `[0,0,0]` |
| `[1,0,2,0,3]` | `[1,2,3,0,0]` |
| `[4,0,0,1]` | `[4,1,0,0]` |

---

## 07. Technical Concepts

- Two-Pointer Technique
- In-Place Array Modification
- Element Compaction
- Stable Element Ordering
- Array Traversal
- Auxiliary Space Optimization

---

## 08. Engineering Perspective

**Efficient array manipulation does not always require additional memory.**

The write-pointer technique allows non-zero elements to be rearranged directly within the original array while preserving their relative order.

Instead of repeatedly swapping zeroes with later elements, this approach performs a single compaction pass followed by zero filling.

**Key Takeaway:** Two Pointers + In-Place Compaction = O(n) Time and O(1) Auxiliary Space.