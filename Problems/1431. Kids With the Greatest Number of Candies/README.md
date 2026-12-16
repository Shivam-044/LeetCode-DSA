# 1431. Kids With the Greatest Number of Candies

**Difficulty:** Easy  
**Topics:** Array · Greedy  
**Core Technique:** Maximum Element & Conditional Comparison

---

## 01. Problem Overview

Given an integer array `candies`, where each element represents the number of candies a child has, and an integer `extraCandies`, determine whether each child can have the greatest number of candies after receiving all the extra candies.

Return a boolean array where each position indicates whether that child can have the greatest number of candies.

### Example 1

**Input:**
```text
candies = [2,3,5,1,3]
extraCandies = 3
```

**Output:**
```text
[true,true,true,false,true]
```

**Explanation:**

The maximum number of candies initially is `5`.

| Child | Candies + Extra | Greatest? |
|---|---:|---|
| 1 | 2 + 3 = 5 | true |
| 2 | 3 + 3 = 6 | true |
| 3 | 5 + 3 = 8 | true |
| 4 | 1 + 3 = 4 | false |
| 5 | 3 + 3 = 6 | true |

---

## 02. Algorithmic Approach

Both implementations use a **Maximum Element Search followed by Conditional Comparison**.

### Execution Logic

1. Find the maximum number of candies currently held by any child.
2. Traverse the original array.
3. Add `extraCandies` to each child's candy count.
4. Compare the new count against the previously calculated maximum.
5. Store `true` if the new count is greater than or equal to the maximum; otherwise, store `false`.
6. Return the resulting boolean list.

### Key Idea

There is no need to modify the original array or sort it.

Finding the maximum once allows every child to be evaluated independently in constant time.

---

## 03. Implementation Details

### 🐍 Python – Maximum Function & List Comprehension

- Uses `max()` to find the maximum candy count.
- Uses list comprehension to evaluate every child.
- Compares `candy + extraCandies` against the maximum.
- Generates the boolean result in a single expression.

### ☕ Java – Iterative Maximum Search

- Uses a `for-each` loop to find the maximum candy count.
- Initializes a boolean result collection using `ArrayList`.
- Traverses the array again to evaluate each child.
- Adds the corresponding boolean result to the collection.

Both implementations follow the same two-pass strategy.

---

## 04. Execution Trace

**Input:**
```text
candies = [2,3,5,1,3]
extraCandies = 3
```

**Step 1: Find Maximum**

```text
maxCandies = 5
```

**Step 2: Evaluate Each Child**

| Child | Original | After Extra | Comparison | Result |
|---|---:|---:|---|---|
| 1 | 2 | 5 | 5 >= 5 | true |
| 2 | 3 | 6 | 6 >= 5 | true |
| 3 | 5 | 8 | 8 >= 5 | true |
| 4 | 1 | 4 | 4 >= 5 | false |
| 5 | 3 | 6 | 6 >= 5 | true |

**Final Output:**
```text
[true,true,true,false,true]
```

---

## 05. Complexity Analysis

Let `n` represent the number of children.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(1) | O(1) |
| Output Space | O(n) | O(n) |

**Analysis:**

- First traversal: O(n) to find the maximum.
- Second traversal: O(n) to evaluate every child.
- Only a constant number of additional variables are used, excluding the output collection.
- No sorting or additional input arrays are required.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---|
| `[2,3,5,1,3]`, extra = 3 | `[true,true,true,false,true]` |
| `[4,2,1,1,2]`, extra = 1 | `[true,false,false,false,false]` |
| `[1,1,1]`, extra = 1 | `[true,true,true]` |
| `[5]`, extra = 0 | `[true]` |
| `[1,2,3]`, extra = 0 | `[false,false,true]` |

---

## 07. Technical Concepts

- Maximum Element Search
- Array Traversal
- Conditional Comparison
- Boolean Arrays and Lists
- List Comprehension
- Two-Pass Algorithm
- Time and Space Complexity

---

## 08. Engineering Perspective

**Precomputation simplifies repeated comparisons.**

Instead of comparing every child against every other child, the maximum value is calculated once and reused throughout the evaluation.

This avoids unnecessary nested loops and keeps the algorithm linear.

**Key Takeaway:** Maximum Element Search + Conditional Evaluation = O(n) Time and O(1) Auxiliary Space.