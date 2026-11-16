# 78. Subsets

**Difficulty:** Medium  
**Topics:** Array · Backtracking · Recursion · Bit Manipulation  
**Approaches:** Backtracking (Python) | Iterative (Java)

## 📌 Problem Overview

Given an integer array `nums` containing unique elements, return all possible subsets (the power set).

The solution must include the empty subset and the original array itself. The order of subsets does not matter.

## ⚡ Approaches

### 🐍 Python — Backtracking

Uses recursive backtracking to explore all possible combinations.

**Algorithm:**
1. Initialize an empty result list.
2. Add a copy of the current `path` to the result.
3. Iterate through elements starting from the current index.
4. Add an element to the path.
5. Recursively explore the remaining elements.
6. Backtrack by removing the last added element.

**Key Concept:** Choose → Explore → Undo.

### ☕ Java — Iterative

Uses an iterative approach to generate subsets by expanding existing subsets.

**Algorithm:**
1. Initialize the result with an empty subset.
2. Iterate through each element in the input array.
3. Record the current number of existing subsets.
4. Create copies of those subsets and add the current element.
5. Add the newly generated subsets to the result.
6. Repeat until all elements are processed.

**Key Concept:** Existing Subsets → Expand → Generate New Subsets.

## ⏱️ Complexity Analysis

Let `n` be the number of elements in the input array.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n × 2ⁿ)` | `O(n × 2ⁿ)` |
| Auxiliary Space | `O(n)` | `O(n)` |
| Output Space | `O(n × 2ⁿ)` | `O(n × 2ⁿ)` |

The auxiliary space excludes the returned result. The output contains exactly `2ⁿ` subsets.

## 🧠 Key Concepts Learned

- Backtracking and Recursion
- Power Set Generation
- Iterative Subset Construction
- Array and List Manipulation
- Deep Copying of Collections
- Time and Space Complexity

## 💡 Core Takeaway

An array containing `n` unique elements has exactly `2ⁿ` possible subsets because every element has two choices: **Include or Exclude**.

Python demonstrates recursive backtracking, while Java demonstrates iterative subset generation.

Both approaches solve the same problem using different problem-solving techniques.