# 13. Roman to Integer

**Difficulty:** Easy  
**Topics:** Hash Table · Math · String  
**Core Technique:** Greedy Traversal & Subtractive Notation

---

## 01. Problem Overview

Given a Roman numeral string `s`, convert it into its corresponding integer.

Roman numerals use seven symbols: I (1), V (5), X (10), L (50), C (100), D (500), M (1000).

When a smaller value appears before a larger value, subtraction is performed.

### Example

**Input:**
```text
s = "MCMXCIV"
```

**Output:**
```text
1994
```

**Explanation:** M + CM + XC + IV = 1000 + 900 + 90 + 4.

---

## 02. Algorithmic Approach

### 🐍 Python – Greedy Traversal

1. Create a dictionary mapping Roman symbols to integer values.
2. Initialize `total = 0`.
3. Traverse the string character by character.
4. If the current value is smaller than the next value, subtract it.
5. Otherwise, add it.
6. Return the final total.

**Key Idea:** Subtract smaller values appearing before larger values; add all others.

---

## 03. Execution Trace

**Input:** `"MCMXCIV"`

| Symbol | Operation | Total |
|---|---|---:|
| M | +1000 | 1000 |
| C | -100 | 900 |
| M | +1000 | 1900 |
| X | -10 | 1890 |
| C | +100 | 1990 |
| I | -1 | 1989 |
| V | +5 | 1994 |

**Final Output:** `1994`

---

## 04. Complexity Analysis

Let `n` = Length of the input string.

| Metric | Complexity |
|---|---|
| Time | O(n) |
| Auxiliary Space | O(1) |

Each character is visited once, and dictionary lookups take O(1) average time.

---

## 05. Technical Concepts

- Hash Map / Dictionary
- Greedy Algorithm
- String Traversal
- Conditional Comparison
- Subtractive Notation

---

## 06. Engineering Perspective

The algorithm efficiently converts Roman numerals by comparing adjacent symbol values rather than handling every possible numeral combination separately.

**Key Takeaway:** Adjacent Value Comparison + Greedy Accumulation = Efficient Roman Numeral Conversion.