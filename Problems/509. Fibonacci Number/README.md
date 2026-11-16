# 509. Fibonacci Number

**Difficulty:** Easy  
**Topics:** Math · Recursion · Dynamic Programming  
**Approaches:** Recursion (Python) | Iteration (Java)

## 📌 Problem Overview

Given an integer `n`, calculate the `n`th Fibonacci number.

The Fibonacci sequence follows:

\[
F(n) = F(n-1) + F(n-2)
\]

With base cases:

- `F(0) = 0`
- `F(1) = 1`

## ⚡ Approaches

### 🐍 Python — Recursive

- Return `n` when `n <= 1`.
- Otherwise, recursively calculate `fib(n-1) + fib(n-2)`.

### ☕ Java — Iterative

- Initialize two variables: `a = 0` and `b = 1`.
- Calculate the next Fibonacci number using `a + b`.
- Update both variables in each iteration.
- Return `b` after reaching the required position.

## ⏱️ Complexity Analysis

| Complexity | Python | Java |
|---|---|---|
| Time | `O(2ⁿ)` | `O(n)` |
| Auxiliary Space | `O(n)` | `O(1)` |

## 🧠 Key Concepts Learned

- Fibonacci Sequence
- Recursive Problem Solving
- Iterative Algorithms
- Recursion Stack
- Time and Space Optimization

## 💡 Beyond the Solution

Both implementations use the same mathematical recurrence, but their efficiency differs significantly.

**Python recursion** repeatedly recalculates overlapping subproblems, while **Java iteration** reuses previously calculated values.

**Engineering Insight:** A correct algorithm solves the problem. An optimized algorithm solves it without wasting computational resources.