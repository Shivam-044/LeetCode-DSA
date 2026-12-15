# 1512. Number of Good Pairs

**Difficulty:** Easy  
**Topics:** Array · Hash Table · Counting  
**Core Technique:** Frequency Counting & Incremental Pair Accumulation

---

## 01. Problem Overview

Given an array of integers `nums`, a **good pair** is a pair of indices `(i, j)` satisfying:

- `nums[i] == nums[j]`
- `i < j`

Return the total number of good pairs in the array.

### Example 1

**Input:**
```text
nums = [1,2,3,1,1,3]
```

**Output:**
```text
4
```

**Explanation:**

The good pairs are:

- `(0,3)`
- `(0,4)`
- `(3,4)`
- `(2,5)`

Total good pairs = `4`.

### Example 2

**Input:**
```text
nums = [1,1,1,1]
```

**Output:**
```text
6
```

Every pair of distinct indices forms a good pair.

---

## 02. Algorithmic Approach

Both implementations use **Frequency Counting with Incremental Pair Accumulation**.

Instead of comparing every possible pair using nested loops, the algorithm maintains a frequency array to track previously encountered elements.

### Execution Logic

1. Initialize a counter `ans = 0`.
2. Create a frequency array of size `101` because the problem constraints allow values from `1` to `100`.
3. Traverse the input array.
4. For every element:
   - Add its existing frequency to the answer.
   - Increment its frequency by one.
5. Return the accumulated answer.

### Why Does It Work?

When an element appears for the first time, it creates no good pairs.

When the same element appears again, every previous occurrence forms a new good pair with it.

Therefore:

\[
\text{New Pairs} = \text{Previous Frequency}
\]

The algorithm counts every valid pair exactly once without explicitly generating pairs.

---

## 03. Implementation Details

### 🐍 Python – Frequency Array

- Initializes a frequency array containing 101 zeroes.
- Uses each number as an index into the frequency array.
- Adds the previously recorded frequency to the result.
- Updates the frequency after counting new pairs.

### ☕ Java – Fixed-Size Frequency Array

- Uses an integer array of size 101.
- Traverses the input using an enhanced `for` loop.
- Accumulates existing frequencies into the pair counter.
- Increments the corresponding frequency after each occurrence.

Both implementations follow identical logic and use constant auxiliary space.

---

## 04. Execution Trace

**Input:**
```text
nums = [1,2,3,1,1,3]
```

| Iteration | Number | Previous Frequency | New Pairs | Total Pairs |
|---|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 |
| 2 | 2 | 0 | 0 | 0 |
| 3 | 3 | 0 | 0 | 0 |
| 4 | 1 | 1 | 1 | 1 |
| 5 | 1 | 2 | 2 | 3 |
| 6 | 3 | 1 | 1 | 4 |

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
| Auxiliary Space | O(1) | O(1) |

**Analysis:**

- Each element is processed exactly once.
- Frequency lookup and updates take O(1) time.
- Both implementations use a fixed-size frequency array of 101 elements.
- No nested loops or additional pair collections are required.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---:|
| `[1,1]` | 1 |
| `[1,2,3]` | 0 |
| `[1,1,1,1]` | 6 |
| `[1,2,1,2,1]` | 4 |
| `[100,100,100]` | 3 |

---

## 07. Technical Concepts

- Frequency Counting
- Hash Table Fundamentals
- Array-Based Frequency Mapping
- Incremental Pair Accumulation
- Combinatorics
- Single-Pass Traversal
- Constant Auxiliary Space

---

## 08. Engineering Perspective

**Counting previously seen occurrences is often more efficient than generating every possible pair.**

For an element appearing `k` times, the total number of good pairs is:

\[
\text{Pairs} = \frac{k(k-1)}{2}
\]

The frequency-based approach builds this count incrementally, adding only the number of previously encountered matching elements.

This eliminates the need for nested loops and reduces the time complexity from O(n²) to O(n).

**Key Takeaway:** Frequency Tracking + Incremental Counting = O(n) Time and O(1) Auxiliary Space.