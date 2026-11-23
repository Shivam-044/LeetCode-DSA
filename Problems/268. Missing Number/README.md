# 268. Missing Number

**Difficulty:** Easy  
**Topics:** Array · Math · Bit Manipulation  
**Core Technique:** Mathematical Summation

## 🎯 Problem Overview

Given an array `nums` containing `n` distinct numbers in the range `[0, n]`, return the only number missing from the array.

### Example

**Input:**
```text
nums = [3,0,1]
```

**Output:**
```text
2
```

## ⚙️ Solution Strategy

Both implementations use the **Arithmetic Sum Formula** to find the missing number without sorting the array.

1. Calculate the expected sum of numbers from `0` to `n` using:

   \[
   S = \frac{n(n+1)}{2}
   \]

2. Calculate the actual sum of all elements in the array.
3. Subtract the actual sum from the expected sum.
4. The difference gives the missing number.

### 🐍 Python — Built-in Summation

- Calculate the expected sum using the arithmetic progression formula.
- Use `sum(nums)` to calculate the actual sum.
- Return the difference.

### ☕ Java — Iterative Summation

- Calculate the expected sum using the same mathematical formula.
- Traverse the array using an enhanced `for` loop.
- Accumulate the actual sum in `actualSum`.
- Return `expectedSum - actualSum`.

**Key Concept:** Expected Sum − Actual Sum = Missing Number.

## ⏱️ Complexity Analysis

Let `n` represent the length of the input array.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n)` | `O(n)` |
| Auxiliary Space | `O(1)` | `O(1)` |

**Why?**
- Each array element is processed exactly once.
- Only a constant number of variables are maintained.
- No sorting or additional data structures are required.

## 🧠 Concepts Strengthened

- Arithmetic Progression
- Array Traversal
- Mathematical Optimization
- Summation Formula
- Time and Space Complexity

## 💡 Engineering Insight

**Sometimes mathematics eliminates the need for searching.**

Instead of sorting the array or checking every possible number, calculate the theoretical sum and compare it with the actual sum.

A simple mathematical property transforms the problem into a single-pass `O(n)` solution with `O(1)` auxiliary space.

---

*Practice Focus: Mathematical problem-solving and space-efficient array algorithms.*