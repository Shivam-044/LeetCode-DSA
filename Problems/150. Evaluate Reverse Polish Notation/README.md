# 150. Evaluate Reverse Polish Notation

**Difficulty:** Medium  
**Topics:** Stack · Math · Array  
**Core Technique:** Stack-Based Expression Evaluation

---

## 🎯 Problem Overview

You are given an array of strings `tokens` representing an arithmetic expression in **Reverse Polish Notation (RPN)**.

Evaluate the expression and return the integer result.

Valid operators are:

- Addition (`+`)
- Subtraction (`-`)
- Multiplication (`*`)
- Division (`/`)

**Important Rules:**

- Operands are integers.
- Division truncates toward zero.
- The expression is guaranteed to be valid.
- Division by zero will not occur.

### Example 1

**Input:**
```text
tokens = ["2", "1", "+", "3", "*"]
```

**Output:**
```text
9
```

**Explanation:**

```text
(2 + 1) * 3 = 9
```

### Example 2

**Input:**
```text
tokens = ["4", "13", "5", "/", "+"]
```

**Output:**
```text
6
```

**Explanation:**

```text
4 + (13 / 5) = 4 + 2 = 6
```

---

## ⚙️ Solution Strategy

All three implementations use a **Stack-Based Evaluation** approach.

A stack is ideal for RPN because operands are pushed onto the stack, and operators consume the most recently added operands.

### 🐍 Python – Stack-Based Evaluation

1. Initialize an empty stack.
2. Iterate through each token.
3. If the token is a number, convert it to an integer and push it onto the stack.
4. If the token is an operator:
   - Pop the required operands.
   - Perform the corresponding arithmetic operation.
   - Push the calculated result back onto the stack.
5. Return the final stack element.

**Division Handling:** Uses `int(float(a) / b)` to truncate the result toward zero.

### ☕ Java – Stack-Based Evaluation

1. Initialize a stack of integers.
2. Traverse the tokens.
3. Convert numeric tokens into integers and push them onto the stack.
4. For an operator, pop two operands (`b` first, then `a`).
5. Perform the appropriate arithmetic operation and push the result.
6. Return the final stack element.

**Division Handling:** Java integer division automatically truncates toward zero.

### ⚡ C++ – Stack-Based Evaluation

1. Initialize an integer stack.
2. Iterate through the token array.
3. Convert numeric strings into integers and push them onto the stack.
4. For operators, retrieve and remove the top two operands.
5. Perform the arithmetic operation and push the result back.
6. Return the remaining stack element.

**Division Handling:** C++ integer division truncates toward zero.

---

## 🔍 Dry Run

**Input:**
```text
tokens = ["2", "1", "+", "3", "*"]
```

| Token | Operation | Stack |
|---|---|---|
| `2` | Push 2 | `[2]` |
| `1` | Push 1 | `[2, 1]` |
| `+` | 2 + 1 = 3 | `[3]` |
| `3` | Push 3 | `[3, 3]` |
| `*` | 3 × 3 = 9 | `[9]` |

**Final Output:**
```text
9
```

---

## ⚠️ Important: Operand Order

For subtraction and division, operand order matters.

Always pop the second operand (`b`) first, followed by the first operand (`a`).

Then calculate:

| Operator | Operation |
|---|---|
| `+` | a + b |
| `-` | a - b |
| `*` | a × b |
| `/` | a / b |

For example:

```text
tokens = ["10", "3", "-"]

10 - 3 = 7
```

Reversing the operands would produce an incorrect result.

---

## ⏱️ Complexity Analysis

Let `n` be the total number of tokens.

| Metric | Python | Java | C++ |
|---|---|---|---|
| Time Complexity | O(n) | O(n) | O(n) |
| Auxiliary Space | O(n) | O(n) | O(n) |

**Why?**

- Every token is processed exactly once.
- Stack operations such as push and pop take O(1) time.
- In the worst case, the stack can contain O(n) operands.

---

## 🧪 Edge Cases & Boundaries

- **Single Number:** `["42"]` → `42`
- **Negative Numbers:** `["-2", "3", "*"]` → `-6`
- **Subtraction:** `["5", "8", "-"]` → `-3`
- **Division:** `["7", "-3", "/"]` → `-2` (truncated toward zero).
- **Multiple Operators:** `["2", "3", "+", "4", "*"]` → `20`

---

## 🧠 Concepts Strengthened

- Stack Data Structure (LIFO)
- Reverse Polish Notation
- Expression Evaluation
- Operator Precedence Through Stack Processing
- Integer Division and Truncation
- Operand Ordering
- Arithmetic Operations

---

## 💡 Engineering Insight

**A stack eliminates the need for parentheses or complex expression parsing in Reverse Polish Notation.**

Each operator directly consumes its required operands, performs the calculation, and pushes the result back.

This makes expression evaluation straightforward and efficient.

**Practice Focus:** Stack manipulation, expression evaluation, and handling arithmetic operators correctly.