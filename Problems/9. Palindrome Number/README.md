# 9. Palindrome Number

**Difficulty:** Easy  
**Topics:** Math · String  
**Core Technique:** String Reversal & Half Integer Reversal

---

## 01. Problem Overview

Given an integer `x`, return `true` if `x` is a palindrome, otherwise return `false`.

A **palindrome number** reads the same forward and backward.

### Example 1

**Input:**
```text
x = 121
```

**Output:**
```text
true
```

**Explanation:**

Reading `121` backward also gives `121`.

### Example 2

**Input:**
```text
x = -121
```

**Output:**
```text
false
```

**Explanation:**

Reading backward gives `121-`, which is not the same as the original number.

### Example 3

**Input:**
```text
x = 10
```

**Output:**
```text
false
```

**Explanation:**

Reversing `10` gives `01`, which is not equal to `10`.

---

## 02. Algorithmic Approach

The Python and Java implementations use two different strategies to determine whether an integer is a palindrome.

### Python – String Reversal

The Python implementation converts the integer into a string and compares it with its reversed version.

**Execution Logic:**

1. Convert the integer into a string using `str(x)`.
2. Reverse the string using slicing (`[::-1]`).
3. Compare the original and reversed strings.
4. Return `true` if both are identical; otherwise, return `false`.

**Key Idea:**

Python's slicing operation provides a concise way to reverse a string without manually traversing its characters.

### Java – Half Integer Reversal

The Java implementation uses mathematical operations to reverse only half of the integer.

**Execution Logic:**

1. Check whether the number is negative or ends with zero (except zero itself).
2. Initialize `reversedHalf = 0`.
3. Extract the last digit using `% 10`.
4. Append the extracted digit to `reversedHalf`.
5. Remove the last digit from the original number using `/ 10`.
6. Continue until the original number becomes smaller than or equal to the reversed half.
7. Compare the remaining half with the reversed half.

**Final Comparison:**

```text
Even number of digits:
x == reversedHalf

Odd number of digits:
x == reversedHalf / 10
```

For odd-length numbers, the middle digit is ignored because it does not affect palindrome symmetry.

**Key Idea:** Reversing only half the number avoids unnecessary calculations and prevents integer overflow.

---

## 03. Implementation Details

### Python – String-Based Comparison

- Uses `str()` to convert the integer into a string.
- Uses reverse slicing to generate the reversed string.
- Compares both strings directly.
- Automatically handles negative numbers because their reversed representation differs.

**Design Advantage:** Simple, readable, and concise implementation.

### Java – Mathematical Half Reversal

- Uses modulo (`%`) to extract individual digits.
- Uses integer division (`/`) to remove digits.
- Reverses only half of the number.
- Handles negative numbers and trailing zeroes explicitly.
- Avoids reversing the entire integer.

**Design Advantage:** No string conversion and constant auxiliary space.

---

## 04. Execution Trace

**Input:**
```text
x = 1221
```

### Java – Half Integer Reversal

| Iteration | Original Half (x) | Reversed Half |
|---|---:|---:|
| Initial | 1221 | 0 |
| 1 | 122 | 1 |
| 2 | 12 | 12 |

The loop stops because `x` is no longer greater than `reversedHalf`.

**Final Comparison:**

```text
x == reversedHalf

12 == 12

true
```

**Final Output:**
```text
true
```

### Odd-Length Example

**Input:**
```text
x = 12321
```

After half reversal:

```text
x = 12
reversedHalf = 123
```

Ignore the middle digit:

```text
12 == 123 / 10

12 == 12

true
```

---

## 05. Complexity Analysis

Let `d` represent the number of digits in the integer.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(d) | O(d) |
| Auxiliary Space | O(d) | O(1) |

**Analysis:**

- Python converts the integer into a string and creates a reversed string, requiring O(d) time and space.
- Java processes only half of the digits.
- Java uses a constant number of integer variables.
- Both approaches take linear time relative to the number of digits.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---|
| `121` | true |
| `-121` | false |
| `10` | false |
| `0` | true |
| `1221` | true |
| `12321` | true |
| `123` | false |
| `100` | false |

---

## 07. Technical Concepts

- String Manipulation
- String Reversal
- Integer Arithmetic
- Modulo Operator
- Digit Extraction
- Integer Division
- Overflow Prevention
- Odd and Even Length Handling

---

## 08. Engineering Perspective

**A simple problem can have different optimization opportunities depending on the programming language.**

Python provides convenient string operations that make direct reversal straightforward.

Java demonstrates a more mathematical approach by reversing only half of the number, avoiding unnecessary work and additional memory allocation.

The half-reversal technique is particularly useful when solving palindrome problems under constraints that prohibit string conversion or require constant auxiliary space.

**Key Takeaway:** String Reversal + Mathematical Half Reversal = Efficient Palindrome Detection.