# 1929. Concatenation of Array

**Difficulty:** Easy  
**Topics:** Array · Simulation  
**Core Technique:** Array Concatenation & Sequential Copying

---

## 01. Problem Overview

Given an integer array `nums` of length `n`, create a new array `ans` of length `2n` such that:

```text
ans = nums + nums
```

In other words, the resulting array contains two consecutive copies of the original array.

Return the concatenated array.

### Example 1

**Input:**
```text
nums = [1,2,1]
```

**Output:**
```text
[1,2,1,1,2,1]
```

**Explanation:**

The original array is repeated twice:

```text
First Copy:  [1,2,1]
Second Copy: [1,2,1]

Result:      [1,2,1,1,2,1]
```

### Example 2

**Input:**
```text
nums = [1,3,2,1]
```

**Output:**
```text
[1,3,2,1,1,3,2,1]
```

---

## 02. Algorithmic Approach

Both implementations use **Array Concatenation**, but employ different techniques.

### 🐍 Python – Direct List Concatenation

The Python implementation uses the built-in `+` operator to concatenate two lists.

**Execution Logic:**

1. Take the original array `nums`.
2. Concatenate it with itself using `nums + nums`.
3. Return the newly created list.

**Key Idea:** Python handles the allocation and copying internally, eliminating the need for an explicit loop.

### ☕ Java – Preallocated Array & Indexed Copying

The Java implementation manually constructs the concatenated array.

**Execution Logic:**

1. Calculate the original array length `n`.
2. Create a new integer array of size `2n`.
3. Iterate through the original array.
4. Copy each element into two positions:
   - First copy: `ans[i]`
   - Second copy: `ans[i+n]`
5. Return the resulting array.

**Key Idea:** Use offset-based indexing to place two copies of each element into their corresponding positions.

---

## 03. Index Mapping

The transformation follows two simple relationships:

```text
ans[i]     = nums[i]
ans[i + n] = nums[i]
```

For every index `i` in the original array:

- The first copy occupies indices `0` through `n-1`.
- The second copy occupies indices `n` through `2n-1`.

This guarantees that the original ordering is preserved in both copies.

---

## 04. Execution Trace

**Input:**
```text
nums = [1,2,1]
n = 3
```

| Iteration | i | nums[i] | First Position | Second Position |
|---|---:|---:|---:|---:|
| 1 | 0 | 1 | ans[0] = 1 | ans[3] = 1 |
| 2 | 1 | 2 | ans[1] = 2 | ans[4] = 2 |
| 3 | 2 | 1 | ans[2] = 1 | ans[5] = 1 |

**Final Output:**
```text
[1,2,1,1,2,1]
```

---

## 05. Complexity Analysis

Let `n` represent the length of the original array.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(n) | O(n) |
| Output Size | 2n | 2n |

**Analysis:**

- Both implementations create a new collection containing `2n` elements.
- Every original element is copied exactly twice.
- Python performs concatenation through the built-in list operation.
- Java uses one traversal with two indexed assignments per iteration.
- The required output allocation dominates the space complexity.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---|
| `[1]` | `[1,1]` |
| `[1,2]` | `[1,2,1,2]` |
| `[1,2,1]` | `[1,2,1,1,2,1]` |
| `[0,0,0]` | `[0,0,0,0,0,0]` |
| `[1,3,2,1]` | `[1,3,2,1,1,3,2,1]` |

---

## 07. Technical Concepts

- Array Concatenation
- List Operations
- Preallocated Arrays
- Indexed Copying
- Offset-Based Indexing
- Linear-Time Traversal
- Memory Allocation

---

## 08. Engineering Perspective

**Choose the simplest operation that directly expresses the required transformation.**

Python's list concatenation provides a concise way to duplicate an array, while Java's preallocated array and indexed assignments provide explicit control over memory allocation and element placement.

Both approaches achieve O(n) time complexity and require O(n) output space.

**Key Takeaway:** Array Concatenation + Sequential Copying = Simple O(n) Array Construction.