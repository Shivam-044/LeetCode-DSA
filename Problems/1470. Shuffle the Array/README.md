# 1470. Shuffle the Array

**Difficulty:** Easy  
**Topics:** Array · Simulation  
**Core Technique:** Index Mapping & Array Interleaving

---

## 01. Problem Overview

Given an array containing `2n` elements in the following structure:

```text
[x1, x2, ..., xn, y1, y2, ..., yn]
```

Rearrange the array into the alternating sequence:

```text
[x1, y1, x2, y2, ..., xn, yn]
```

Return the shuffled array.

### Example 1

**Input:**
```text
nums = [2,5,1,3,4,7]
n = 3
```

**Output:**
```text
[2,3,5,4,1,7]
```

**Explanation:**

| Original Position | Element | New Position |
|---|---:|---:|
| First half: 0 | 2 | 0 |
| Second half: 3 | 3 | 1 |
| First half: 1 | 5 | 2 |
| Second half: 4 | 4 | 3 |
| First half: 2 | 1 | 4 |
| Second half: 5 | 7 | 5 |

---

## 02. Algorithmic Approach

Both implementations use **Direct Index Mapping with Sequential Interleaving**.

The input consists of two equal-sized groups:

- First half: `nums[0 ... n-1]`
- Second half: `nums[n ... 2n-1]`

The goal is to pick one element from each half alternately.

### Execution Logic

1. Create a result array of size `2n`.
2. Iterate from `0` to `n-1`.
3. Select the element from the first half using `nums[i]`.
4. Select the corresponding element from the second half using `nums[i+n]`.
5. Place them in consecutive positions in the result.
6. Return the shuffled array.

### Index Mapping

The transformation follows two simple relationships:

```text
ans[2*i]     = nums[i]
ans[2*i + 1] = nums[i + n]
```

This ensures that every pair of corresponding elements occupies adjacent positions.

---

## 03. Implementation Design

### 🐍 Python – Dynamic List Construction

- Uses an initially empty list.
- Traverses the first half of the input.
- Appends one element from each half during every iteration.
- Automatically grows the result list.
- Returns the completed shuffled sequence.

**Design Advantage:** Concise implementation using sequential appends.

### ☕ Java – Preallocated Array & Direct Indexing

- Creates an integer array of size `2n`.
- Uses direct index mapping to determine element positions.
- Places elements at `2*i` and `2*i+1`.
- Returns the completed array.

**Design Advantage:** Preallocation avoids dynamic resizing and provides predictable memory allocation.

---

## 04. Execution Trace

**Input:**
```text
nums = [2,5,1,3,4,7]
n = 3
```

| Iteration | i | nums[i] | nums[i+n] | Result |
|---|---:|---:|---:|---|
| 1 | 0 | 2 | 3 | [2,3] |
| 2 | 1 | 5 | 4 | [2,3,5,4] |
| 3 | 2 | 1 | 7 | [2,3,5,4,1,7] |

**Final Output:**
```text
[2,3,5,4,1,7]
```

---

## 05. Complexity Analysis

Let `n` represent the number of elements in each half.

| Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(n) | O(n) |
| Output Size | 2n | 2n |

**Analysis:**

- Every input element is accessed exactly once.
- Each iteration performs two element insertions or assignments.
- A separate result array is created.
- No sorting, nested loops, or additional data structures are required.

The O(n) space usage comes from the required output array.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---|
| `[2,5]`, n = 1 | `[2,5]` |
| `[1,2,3,4]`, n = 2 | `[1,3,2,4]` |
| `[2,5,1,3,4,7]`, n = 3 | `[2,3,5,4,1,7]` |
| `[1,1,2,2]`, n = 2 | `[1,2,1,2]` |

---

## 07. Technical Concepts

- Array Indexing
- Direct Index Mapping
- Sequential Interleaving
- Dynamic List Construction
- Preallocated Arrays
- Linear-Time Traversal
- Memory Allocation

---

## 08. Engineering Perspective

**A predictable data layout can often be transformed through index arithmetic alone.**

This problem does not require sorting, swapping, or complicated data manipulation.

By identifying the relationship between the two halves, the transformation becomes a straightforward mapping operation.

Python uses dynamic list construction, while Java uses preallocated memory and direct index assignment.

Both achieve O(n) time complexity.

**Key Takeaway:** Index Mapping + Sequential Interleaving = Simple and Efficient Array Transformation.