# 169. Majority Element

**Difficulty:** Easy  
**Topics:** Array · Hash Table · Divide and Conquer  
**Core Technique:** Boyer-Moore Voting Algorithm

---

## 01. Problem Overview

Given an integer array `nums` of size `n`, return the **majority element**.

A majority element is an element that appears more than:

\[
\left\lfloor \frac{n}{2} \right\rfloor
\]

times in the array.

The problem guarantees that a majority element exists.

### Example 1

**Input:**
```text
nums = [3,2,3]
```

**Output:**
```text
3
```

**Explanation:** The element `3` appears twice, which is more than half the array length.

### Example 2

**Input:**
```text
nums = [2,2,1,1,1,2,2]
```

**Output:**
```text
2
```

---

## 02. Algorithmic Approach

Both implementations use the **Boyer-Moore Voting Algorithm**, which identifies the majority element through candidate selection and frequency cancellation.

Instead of counting every element individually, the algorithm maintains two variables:

- **Candidate (`e` / `candidate`):** Stores the current majority candidate.
- **Count (`c` / `count`):** Tracks the candidate's voting balance.

### Execution Logic

1. Initialize the count to `0`.
2. Traverse every element in the array.
3. If the count becomes `0`, select the current element as the new candidate.
4. If the current element matches the candidate, increment the count.
5. Otherwise, decrement the count.
6. After traversal, return the final candidate.

### Why Does It Work?

The algorithm uses a cancellation principle:

- Every occurrence of a different element cancels one occurrence of the current candidate.
- Since the majority element appears more than all other elements combined, it cannot be completely cancelled.
- Therefore, the final candidate must be the majority element.

**Important:** This implementation relies on the problem's guarantee that a majority element always exists. Without that guarantee, a separate verification pass would be required.

---

## 03. Implementation Details

### 🐍 Python – Candidate Voting

- Uses a variable to maintain the current candidate.
- Uses a counter to track voting balance.
- Changes the candidate whenever the counter reaches zero.
- Returns the final candidate after one traversal.

### ☕ Java – Boyer-Moore Voting

- Uses an integer candidate and counter.
- Traverses the array using an enhanced `for` loop.
- Increments or decrements the counter based on element equality.
- Returns the final candidate.

Both implementations follow identical algorithmic logic.

---

## 04. Execution Trace

**Input:**
```text
nums = [2,2,1,1,1,2,2]
```

| Iteration | Current Element | Candidate | Count |
|---|---:|---:|---:|
| 1 | 2 | 2 | 1 |
| 2 | 2 | 2 | 2 |
| 3 | 1 | 2 | 1 |
| 4 | 1 | 2 | 0 |
| 5 | 1 | 1 | 1 |
| 6 | 2 | 1 | 0 |
| 7 | 2 | 2 | 1 |

**Final Candidate:** `2`

**Final Output:**
```text
2
```

---

## 05. Complexity Analysis

Let `n` represent the length of the input array.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(1) | O(1) |

**Analysis:**

- Every array element is processed exactly once.
- Only two variables are maintained.
- No sorting, additional arrays, or hash maps are required.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---|
| `[3,3,3]` | `3` |
| `[2,2,1,1,1,2,2]` | `2` |
| `[1]` | `1` |
| `[5,5,2]` | `5` |
| `[1,2,1,1,3,1,1]` | `1` |

---

## 07. Technical Concepts

- Boyer-Moore Voting Algorithm
- Candidate Selection
- Frequency Cancellation
- Array Traversal
- Greedy Algorithm
- Constant Auxiliary Space
- Linear-Time Optimization

---

## 08. Engineering Perspective

**Not every frequency problem requires a hash map or sorting.**

The Boyer-Moore Voting Algorithm uses a mathematical observation: an element occurring more than half the time cannot be eliminated through pairwise cancellation with all other elements.

This allows the majority element to be identified in a single traversal using constant extra space.

**Key Takeaway:** Candidate Selection + Counter-Based Cancellation = O(n) Time and O(1) Auxiliary Space.