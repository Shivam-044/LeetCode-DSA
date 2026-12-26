# 3872. Longest Arithmetic Sequence After Changing at Most One Element

**Difficulty:** Medium  
**Topics:** Array · Dynamic Programming · Greedy · Prefix & Suffix  
**Core Technique:** Prefix-Suffix DP & Arithmetic Sequence Merging

---

## 01. Problem Overview

Given an integer array `nums`, you can replace **at most one element** with any integer.

After the replacement, select an arithmetic subarray and return its maximum possible length.

A subarray is arithmetic when the difference between every pair of consecutive elements is constant.

### Example 1

**Input:**
```text
nums = [9,7,5,10,1]
```

**Output:**
```text
5
```

**Explanation:**

Replace `nums[3] = 10` with `3`.

```text
Original:  [9,7,5,10,1]
Modified:  [9,7,5,3,1]

Differences: -2, -2, -2, -2
```

The entire array becomes an arithmetic subarray.

### Example 2

**Input:**
```text
nums = [1,2,6,7]
```

**Output:**
```text
3
```

**Explanation:**

Replace the first element with `-2`.

```text
Modified: [-2,2,6,7]

Selected Subarray: [-2,2,6]
Common Difference: 4
```

---

## 02. Algorithmic Approach

Both implementations use **Prefix-Suffix Dynamic Programming with Greedy Replacement**.

The objective is to find the longest arithmetic subarray possible by changing one element.

Instead of trying every possible replacement value, the algorithm precomputes arithmetic sequence lengths from both directions.

### Execution Logic

**Step 1: Prefix Array**

`pref[i]` stores the length of the longest arithmetic subarray ending at index `i`.

- If the previous two differences are equal, extend the existing sequence.
- Otherwise, start a new sequence of length `2`.

**Step 2: Suffix Array**

`suff[i]` stores the length of the longest arithmetic subarray starting at index `i`.

- If the next two differences are equal, extend the existing sequence.
- Otherwise, start a new sequence of length `2`.

**Step 3: Evaluate Replacement Positions**

For every possible replacement position `i`, consider three possibilities:

1. **Extend the left sequence:** Connect the replacement to the arithmetic subarray ending at `i-1`.
2. **Extend the right sequence:** Connect the replacement to the arithmetic subarray starting at `i+1`.
3. **Merge both sides:** Replace the current element with the midpoint of its two neighbors, allowing the left and right arithmetic sequences to connect.

**Step 4: Validate the Merge**

For both sides to connect, the difference between the neighboring elements must be even.

```text
gap = nums[i+1] - nums[i-1]

step = gap / 2
```

If the neighboring differences match this step, the corresponding prefix and suffix lengths can be combined.

**Step 5: Calculate the Maximum**

Evaluate all valid possibilities and return the largest arithmetic subarray length.

---

## 03. Implementation Details

### ☕ Java – Prefix & Suffix DP

- Creates two arrays to store arithmetic lengths.
- Calculates prefix lengths using a forward traversal.
- Calculates suffix lengths using a backward traversal.
- Evaluates boundary replacements and every interior replacement.
- Uses midpoint validation to merge compatible arithmetic sequences.
- Maintains the maximum achievable length.

### 🐍 Python – Prefix & Suffix DP

- Handles arrays of length `3` or less directly.
- Initializes prefix and suffix arrays with a minimum sequence length of `2`.
- Builds arithmetic sequence lengths from both directions.
- Checks left extension, right extension, and two-sided merging.
- Uses modulo to verify whether the midpoint is an integer.
- Returns the maximum valid length.

Both implementations use the same underlying algorithm.

---

## 04. Understanding Prefix-Suffix Merging

Consider:

```text
nums = [9,7,5,10,1]
```

The original differences are:

```text
[-2, -2, 5, -9]
```

The prefix and suffix arrays are:

| Index | nums[i] | Prefix Length | Suffix Length |
|---|---:|---:|---:|
| 0 | 9 | 1 | 3 |
| 1 | 7 | 2 | 2 |
| 2 | 5 | 3 | 2 |
| 3 | 10 | 2 | 2 |
| 4 | 1 | 2 | 1 |

Consider replacing the element at index `3`.

**Step 1: Calculate the required common difference.**

```text
gap = nums[4] - nums[2]
    = 1 - 5
    = -4

step = -4 / 2
     = -2
```

**Step 2: Check the left sequence.**

```text
nums[2] - nums[1] = -2

Matches the required step.
```

The left arithmetic sequence can be extended.

**Step 3: Check the right sequence.**

There are no additional elements beyond index `4`.

**Step 4: Calculate the merged length.**

```text
merged = 3 + (pref[2] - 1)

       = 3 + (3 - 1)

       = 5
```

**Final Output:**
```text
5
```

---

## 05. Three Replacement Strategies

| Strategy | Objective |
|---|---|
| Left Extension | Extend an existing arithmetic sequence from the left. |
| Right Extension | Extend an existing arithmetic sequence from the right. |
| Two-Sided Merge | Connect left and right sequences using a suitable midpoint. |

The algorithm also handles replacement at the first or last position separately through prefix and suffix lengths.

---

## 06. Complexity Analysis

Let `n` represent the length of the input array.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(n) | O(n) |

**Analysis:**

- Prefix construction requires O(n).
- Suffix construction requires O(n).
- Replacement evaluation requires O(n).
- Two additional arrays store prefix and suffix information.
- Each replacement position is evaluated in constant time.

**Overall:** O(n) Time and O(n) Auxiliary Space.

---

## 07. Boundary Conditions

| Scenario | Expected Output |
|---|---:|
| `[9,7,5,10,1]` | 5 |
| `[1,2,6,7]` | 3 |
| `[1,3,5,7]` | 4 |
| `[1,2,3,4]` | 4 |
| `[1,5,9,20]` | 3 |

---

## 08. Technical Concepts

- Prefix Dynamic Programming
- Suffix Dynamic Programming
- Arithmetic Progressions
- Subarray Analysis
- Greedy Replacement
- Midpoint Calculation
- Difference-Based Sequence Validation
- Space-Time Optimization

---

## 09. Engineering Perspective

**Precomputation eliminates repeated work when evaluating multiple modification positions.**

Instead of rebuilding arithmetic sequences for every possible replacement, prefix and suffix arrays preserve useful information about existing sequences.

The midpoint condition then determines whether two independently calculated sequences can be merged through a single replacement.

This turns a potentially expensive repeated-search problem into a linear-time algorithm.

**Key Takeaway:** Prefix DP + Suffix DP + Greedy Replacement = O(n) Arithmetic Subarray Optimization.