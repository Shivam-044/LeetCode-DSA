# 2894. Divisible and Non-divisible Sums Difference

**Difficulty:** Easy  
**Topics:** Math · Iteration · Arithmetic Progression  
**Core Technique:** Conditional Summation & Modulo Filtering

---

## 🎯 Problem Overview

Given two positive integers `n` and `m`, calculate the difference between two sums within the inclusive range `[1, n]`:

- **`num1`**: Sum of all integers that are not divisible by `m`.
- **`num2`**: Sum of all integers that are divisible by `m`.

Return `num1 - num2`.

### Example

**Input:**
```text
n = 10, m = 3
```

**Output:**
```text
19
```

**Explanation:**

- Non-divisible by `3`: `1 + 2 + 4 + 5 + 7 + 8 + 10 = 37`
- Divisible by `3`: `3 + 6 + 9 = 18`
- Difference: `37 - 18 = 19`

---

## ⚙️ Solution Strategy

Both implementations use a single-pass linear scan with modulo-based partitioning (`i % m != 0`) to separate numbers into two accumulators.

### 🐍 Python – Range Iteration with Modulo Partitioning

1. Initialize two accumulators: `num1 = 0` and `num2 = 0`.
2. Iterate from `0` to `n` inclusive using `range(n + 1)`.
3. Check divisibility using `i % m != 0`.
   - True → Add `i` to `num1`.
   - False → Add `i` to `num2`.
4. Return `num1 - num2`.

**Note:** The Python implementation includes `0`, which contributes nothing to either sum. Starting from `1` would also be valid.

### ☕ Java – Indexed Loop with Modulo Partitioning

1. Initialize two integer accumulators: `num1 = 0` and `num2 = 0`.
2. Iterate from `1` to `n` inclusive.
3. Use the modulo operator (`%`) to check divisibility.
4. Add each number to its corresponding accumulator.
5. Return `num1 - num2`.

---

## 🔍 Dry Run

**Input:** `n = 10, m = 3`

| Number | Divisibility | Accumulator |
|---|---|---|
| 1, 2 | Not divisible | num1 = 3 |
| 3 | Divisible | num2 = 3 |
| 4, 5 | Not divisible | num1 = 12 |
| 6 | Divisible | num2 = 9 |
| 7, 8 | Not divisible | num1 = 27 |
| 9 | Divisible | num2 = 18 |
| 10 | Not divisible | num1 = 37 |

**Final Calculation:**

```text
num1 = 37
num2 = 18

Answer = 37 - 18 = 19
```

---

## ⏱️ Complexity Analysis

| Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(1) | O(1) |

**Why?**

- Both implementations visit every number in the given range exactly once.
- Only two accumulator variables are used.
- No additional arrays or data structures are required.

---

**Python Reference:**

```python
total = n * (n + 1) // 2
k = n // m
num2 = m * k * (k + 1) // 2

return total - 2 * num2
```

This is an alternative mathematical optimization, not the implementation used in the provided Python and Java solutions.

---

## 🧪 Edge Cases & Boundaries

- **`m > n`:** No numbers are divisible by `m`. The answer is the total sum.
- **`m == 1`:** Every number is divisible by `1`. The answer is the negative total sum.
- **`n == 1`:** Returns `1` when `m > 1`, otherwise `-1`.
- **`n == m`:** Only `n` is divisible by `m`.
- **Python starting from `0`:** Zero does not affect either accumulator.

---

## 🧠 Concepts Strengthened

- Modulo Arithmetic & Divisibility Checking
- Conditional Summation
- Single-Pass Array/Range Iteration
- Arithmetic Progression
- Mathematical Optimization
- Time and Space Complexity Analysis

---

## 💡 Engineering Insight

**Start with iteration, then recognize mathematical patterns.**

A single-pass modulo-based solution is simple, readable, and efficient at O(n) time with O(1) auxiliary space.

However, recognizing the arithmetic progression allows us to eliminate the loop entirely and calculate the answer in O(1) time.

**Practice Focus:** Conditional accumulation, modulo operations, and optimizing linear algorithms using mathematical formulas.