# 1480. Running Sum of 1d Array

**Difficulty:** Easy  
**Topics:** Array · Prefix Sum  
**Core Technique:** In-Place Prefix Sum & Cumulative Addition

---

## 01. Problem Overview

Given an array `nums`, calculate the running sum of its elements.

The running sum at index `i` is defined as the sum of all elements from index `0` to `i`.

```text
runningSum[i] = nums[0] + nums[1] + ... + nums[i]
```

Return the resulting array.

### Example 1

**Input:**
```text
nums = [1,2,3,4]
```

**Output:**
```text
[1,3,6,10]
```

**Explanation:**

| Index | Calculation | Running Sum |
|---|---|---:|
| 0 | 1 | 1 |
| 1 | 1 + 2 | 3 |
| 2 | 1 + 2 + 3 | 6 |
| 3 | 1 + 2 + 3 + 4 | 10 |

### Example 2

**Input:**
```text
nums = [1,1,1,1,1]
```

**Output:**
```text
[1,2,3,4,5]
```

---

## 02. Algorithmic Approach

Both implementations use **In-Place Prefix Sum Construction**.

Instead of maintaining a separate running sum variable or creating another array, each element is updated using the previously calculated cumulative sum.

### Execution Logic

1. Start traversal from index `1`, keeping the first element unchanged.
2. Add the previous element to the current element.
3. Store the updated cumulative sum directly in the current position.
4. Repeat until the end of the array.
5. Return the modified array.

### Core Recurrence

```text
nums[0] = nums[0]

nums[i] = nums[i] + nums[i - 1]
```

After each iteration, `nums[i]` contains the sum of all elements from index `0` through `i`.

**Key Idea:** Reuse the previously calculated prefix sum instead of recalculating the entire sum at every position.

---

## 03. Implementation Details

### 🐍 Python – In-Place Cumulative Update

- Iterates through the array starting from index `1`.
- Adds the previous cumulative sum to the current element.
- Updates the original list directly.
- Returns the modified list.

### ☕ Java – Indexed Prefix Sum Traversal

- Uses a standard `for` loop for array traversal.
- Updates each element using its previous accumulated value.
- Avoids creating an additional array.
- Returns the modified array.

Both implementations follow identical logic and modify the input in-place.

---

## 04. Execution Trace

**Input:**
```text
nums = [1,2,3,4,5]
```

| Iteration | Index | Previous Sum | Current Value | Updated Value |
|---|---:|---:|---:|---:|
| Initial | 0 | — | 1 | 1 |
| 1 | 1 | 1 | 2 | 3 |
| 2 | 2 | 3 | 3 | 6 |
| 3 | 3 | 6 | 4 | 10 |
| 4 | 4 | 10 | 5 | 15 |

**Final Output:**
```text
[1,3,6,10,15]
```

---

## 05. Complexity Analysis

Let `n` represent the length of the input array.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(1) | O(1) |

**Analysis:**

- Every element is visited exactly once after the first element.
- Each iteration performs one addition and one assignment.
- No additional arrays or data structures are created.
- The original array is reused to store the cumulative sums.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---|
| `[1]` | `[1]` |
| `[1,2,3,4]` | `[1,3,6,10]` |
| `[1,1,1,1,1]` | `[1,2,3,4,5]` |
| `[3,1,2,10]` | `[3,4,6,16]` |
| `[-1,-2,-3]` | `[-1,-3,-6]` |

---

## 07. Technical Concepts

- Prefix Sum Technique
- Cumulative Addition
- In-Place Array Modification
- Sequential Array Traversal
- Dynamic State Accumulation
- Space Complexity Optimization

---

## 08. Engineering Perspective

**Prefix sums transform repeated addition into a single-pass computation.**

Instead of calculating the sum of all previous elements again for every position, the algorithm reuses the previously computed result.

This makes the solution efficient, reducing a potentially quadratic approach to linear time while requiring constant auxiliary space.

The same technique is useful in range-sum queries, subarray problems, cumulative frequency calculations, and several dynamic programming problems.

**Key Takeaway:** Prefix Sum + In-Place Updating = O(n) Time and O(1) Auxiliary Space.