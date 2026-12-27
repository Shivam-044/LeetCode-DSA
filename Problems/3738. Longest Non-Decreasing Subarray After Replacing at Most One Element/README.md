# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element

**Difficulty:** Medium  
**Topics:** Array · Dynamic Programming · Greedy  
**Core Technique:** Prefix-Suffix DP & Conditional Sequence Merging

---

## 01. Problem Overview

Given an integer array `nums`, you are allowed to replace at most one element with any integer of your choice.

Return the length of the longest possible **contiguous non-decreasing subarray** after the replacement.

A subarray is non-decreasing if every element is greater than or equal to its previous element.

### Example 1

**Input:**
```text
nums = [1,2,3,1,2]
```

**Output:**
```text
4
```

**Explanation:**

Replace `nums[3] = 1` with `3`.

```text
Original:  [1,2,3,1,2]
Modified:  [1,2,3,3,2]

Longest Subarray: [1,2,3,3]
Length: 4
```

### Example 2

**Input:**
```text
nums = [2,2,2,2,2]
```

**Output:**
```text
5
```

The array is already non-decreasing. No replacement is required.

---

## 02. Algorithmic Approach

Both implementations use **Prefix-Suffix Dynamic Programming** to identify the longest non-decreasing sequences before and after a potential replacement position.

### Step 1: Prefix DP

`pref[i]` stores the length of the longest non-decreasing subarray ending at index `i`.

- If `nums[i] >= nums[i-1]`, extend the previous sequence.
- Otherwise, start a new sequence with length `1`.

### Step 2: Suffix DP

`suff[i]` stores the length of the longest non-decreasing subarray starting at index `i`.

- If `nums[i] <= nums[i+1]`, extend the next sequence.
- Otherwise, start a new sequence with length `1`.

### Step 3: Evaluate Replacement Positions

For every index `i`, calculate:

```text
left  = pref[i-1] if i > 0 else 0
right = suff[i+1] if i < n-1 else 0
```

Consider three possibilities:

**A. Extend the Left Sequence**

Replace the current element with a suitable value to extend the left sequence.

```text
length = left + 1
```

**B. Extend the Right Sequence**

Replace the current element with a suitable value to extend the right sequence.

```text
length = right + 1
```

**C. Merge Both Sequences**

If:

```text
nums[i-1] <= nums[i+1]
```

A replacement value can be selected between the neighboring values, connecting both sequences.

```text
length = left + right + 1
```

If the neighboring values do not satisfy this condition, merging both sides is impossible.

The algorithm evaluates every replacement position and maintains the maximum result.

---

## 03. Implementation Details

### Java – Prefix & Suffix DP

- Creates two arrays to store prefix and suffix lengths.
- Calculates non-decreasing sequences using forward and backward traversals.
- Uses conditional expressions to update sequence lengths.
- Evaluates every possible replacement position.
- Uses `Math.max()` to maintain the optimal result.
- Checks neighboring elements before merging sequences.

### Python – Prefix & Suffix DP

- Initializes prefix and suffix arrays with a default length of `1`.
- Builds the prefix array from left to right.
- Builds the suffix array from right to left.
- Initializes the answer using the longest existing prefix sequence.
- Evaluates left extension, right extension, and two-sided merging.
- Returns the maximum achievable length.

Both implementations use the same underlying DP strategy.

---

## 04. Understanding Prefix-Suffix Merging

Consider:

```text
nums = [1,2,3,1,2]
```

The prefix and suffix arrays are:

```text
Prefix: [1,2,3,1,2]
Suffix: [3,2,1,2,1]
```

| Index | Value | Prefix Length | Suffix Length |
|---|---:|---:|---:|
| 0 | 1 | 1 | 3 |
| 1 | 2 | 2 | 2 |
| 2 | 3 | 3 | 1 |
| 3 | 1 | 1 | 2 |
| 4 | 2 | 2 | 1 |

Consider replacing the element at index `3`.

**Step 1: Calculate Left and Right Lengths**

```text
left = pref[2] = 3
right = suff[4] = 1
```

**Step 2: Check the Connection Condition**

```text
nums[2] <= nums[4]

3 <= 2  → False
```

Both sides cannot be merged.

**Step 3: Extend the Better Side**

```text
length = max(3, 1) + 1
       = 4
```

**Final Output:**

```text
4
```

---

## 05. Complexity Analysis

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

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---:|
| `[1,2,3,1,2]` | 4 |
| `[2,2,2,2,2]` | 5 |
| `[1]` | 1 |
| `[1,2,3,4,5]` | 5 |
| `[5,4,3]` | 2 |
| `[1,2,7,4,5]` | 5 |

---

## 07. Technical Concepts

- Prefix Dynamic Programming
- Suffix Dynamic Programming
- Non-Decreasing Sequences
- Contiguous Subarray Analysis
- Greedy Replacement
- Two-Sided Sequence Merging
- Boundary Condition Handling
- Linear-Time Optimization

---

## 08. Engineering Perspective

**Precomputation turns a replacement problem into an efficient sequence-merging problem.**

Instead of trying different replacement values or rebuilding subarrays repeatedly, prefix and suffix arrays preserve the maximum valid sequence lengths around every position.

The neighboring-element condition determines whether both sides can be connected through a single replacement.

This reduces the problem to three linear passes without nested traversal.

**Key Takeaway:** Prefix DP + Suffix DP + Conditional Merging = O(n) Time and O(n) Auxiliary Space.

---

**Original Problem:** [LeetCode 3738 – Longest Non-Decreasing Subarray After Replacing at Most One Element](https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/).