# 90. Subsets II

**Difficulty:** Medium  
**Topics:** Array · Backtracking · Sorting · Recursion  
**Approaches:** Backtracking (Python) | Iterative (Java)

## 📌 Problem Overview

Given an integer array `nums` that may contain duplicates, return all possible subsets (the power set).

The solution must not contain duplicate subsets.

## ⚡ Approaches

### 🐍 Python — Backtracking

Uses sorting and recursive backtracking to generate unique subsets.

**Algorithm:**
1. Sort the input array.
2. Add the current `path` to the result.
3. Explore elements starting from the current index.
4. Skip duplicates at the same recursion level using:
   `if i > start and nums[i] == nums[i - 1]`
5. Choose an element, recursively explore, and backtrack.

**Key Concept:** Sorting + Duplicate Skipping + Backtracking.

### ☕ Java — Iterative

Uses an iterative subset-generation technique.

**Algorithm:**
1. Sort the input array.
2. Initialize the result with an empty subset.
3. Iterate through each element.
4. For a duplicate element, generate new subsets only from those created during the previous iteration.
5. Copy existing subsets, append the current element, and add them to the result.

**Key Concept:** Sorting + Controlled Subset Expansion.

## ⏱️ Complexity Analysis

Let `n` be the number of elements in the input array.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n × 2ⁿ)` | `O(n × 2ⁿ)` |
| Auxiliary Space | `O(n)` | `O(n)` |
| Output Space | `O(n × 2ⁿ)` | `O(n × 2ⁿ)` |

The complexity accounts for generating and copying subsets. The auxiliary space excludes the returned result.

## 🧠 Key Concepts Learned

- Backtracking and Recursion
- Sorting and Duplicate Handling
- Power Set Generation
- Iterative vs Recursive Approaches
- Array and List Manipulation
- Space and Time Complexity

## 💡 Core Takeaway

Sorting makes duplicate elements adjacent, allowing us to avoid generating duplicate subsets.

**Python** demonstrates recursive backtracking, while **Java** demonstrates iterative subset expansion. Both approaches efficiently generate all unique subsets.