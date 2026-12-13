# 1486. XOR Operation in an Array

**Difficulty:** Easy  
**Topics:** Bit Manipulation · Math  
**Core Technique:** Bitwise XOR & Prefix XOR Optimization

---

## 01. Problem Overview

You are given two integers `n` and `start`.

Create an array `nums` where:

\[
nums[i] = start + 2 \times i
\]

for every index `0 <= i < n`.

Return the bitwise XOR of all elements in the array.

### Example 1

**Input:**
```text
n = 5, start = 0
```

**Output:**
```text
8
```

**Explanation:**

```text
nums = [0, 2, 4, 6, 8]

0 ^ 2 ^ 4 ^ 6 ^ 8 = 8
```

### Example 2

**Input:**
```text
n = 4, start = 3
```

**Output:**
```text
8
```

**Explanation:**

```text
nums = [3, 5, 7, 9]

3 ^ 5 ^ 7 ^ 9 = 8
```

---

## 02. Algorithmic Approach

The Python and Java implementations use two different strategies to calculate the XOR.

### 🐍 Python – Mathematical Prefix XOR Optimization

The Python implementation eliminates the need to generate the array or iterate through its elements.

It uses the mathematical pattern of cumulative XOR:

\[
F(x) = 0 \oplus 1 \oplus 2 \oplus \cdots \oplus x
\]

The result follows a repeating pattern based on `x % 4`:

| `x % 4` | XOR Result |
|---|---|
| 0 | x |
| 1 | 1 |
| 2 | x + 1 |
| 3 | 0 |

**Execution Logic:**

1. Separate the lowest bit of `start` from the remaining bits.
2. Calculate the starting value of the higher bits using `start >> 1`.
3. Use the prefix XOR function to calculate the XOR of the required consecutive range.
4. XOR the two prefix results to obtain the range XOR.
5. Restore the higher bits using a left shift.
6. Combine the result with the lowest bit, which contributes only when both `start` and `n` are odd.

**Key Idea:** Use the repeating XOR pattern and bit manipulation to calculate the answer in constant time.

### ☕ Java – Direct XOR Iteration

The Java implementation uses a straightforward iterative approach.

**Execution Logic:**

1. Initialize `result = 0`.
2. Iterate from `0` to `n - 1`.
3. Calculate each element using `start + 2 * i`.
4. Apply the XOR operator (`^=`) to accumulate the result.
5. Return the final XOR value.

**Key Idea:** Generate each array element mathematically and directly accumulate its XOR without creating an additional array.

---

## 03. Execution Trace

**Input:**
```text
n = 5, start = 0
```

### Java – Iterative XOR

| Iteration | i | Element | XOR Result |
|---|---:|---:|---:|
| 1 | 0 | 0 | 0 |
| 2 | 1 | 2 | 2 |
| 3 | 2 | 4 | 6 |
| 4 | 3 | 6 | 0 |
| 5 | 4 | 8 | 8 |

**Final Output:**
```text
8
```

### Python – Prefix XOR Optimization

```text
start = 0
n = 5

s = start >> 1 = 0
e = start & n & 1 = 0

XOR of range [0, 4] = 4
res = 4

Final = (4 << 1) | 0
      = 8
```

**Final Output:** `8`

---

## 04. Complexity Analysis

Let `n` represent the number of elements in the conceptual array.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(1) | O(n) |
| Auxiliary Space | O(1) | O(1) |

**Analysis:**

- **Python:** Uses a constant number of mathematical and bitwise operations. No iteration or additional array is required.
- **Java:** Iterates through all `n` elements, accumulating their XOR using a single variable.
- Both implementations use constant auxiliary space.

---

## 05. Boundary Conditions

| Scenario | Expected Output |
|---|---:|
| `n = 1, start = 7` | 7 |
| `n = 5, start = 0` | 8 |
| `n = 4, start = 3` | 8 |
| `n = 3, start = 1` | 7 |
| `n = 2, start = 5` | 12 |

---

## 06. Technical Concepts

- Bitwise XOR (`^`)
- XOR Associativity and Commutativity
- Prefix XOR Mathematics
- Binary Representation
- Bitwise Left and Right Shifts
- Modulo-Based XOR Patterns
- Algorithmic Optimization

---

## 07. Engineering Perspective

**Mathematical patterns can eliminate unnecessary iteration.**

The Java implementation demonstrates a clean linear-time solution using direct XOR accumulation.

The Python implementation takes a different route by exploiting the repeating pattern of cumulative XOR and separating the least significant bit from the remaining bits.

This reduces the computation from O(n) to O(1) time without sacrificing correctness.

**Key Takeaway:** Bit Manipulation + Prefix XOR Mathematics = Constant-Time Array XOR.