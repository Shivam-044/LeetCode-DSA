# 412. Fizz Buzz

**Difficulty:** Easy  
**Topics:** Math · String · Simulation  
**Core Technique:** Conditional Logic & Divisibility Checking

---

## 01. Problem Overview

Given an integer `n`, return a string array containing the numbers from `1` to `n`, following these rules:

| Condition | Output |
|---|---|
| Divisible by both 3 and 5 | `"FizzBuzz"` |
| Divisible by 3 | `"Fizz"` |
| Divisible by 5 | `"Buzz"` |
| Neither | Number as a string |

### Example

**Input:**
```text
n = 15
```

**Output:**
```text
["1","2","Fizz","4","Buzz","Fizz","7","8","Fizz","Buzz",
 "11","Fizz","13","14","FizzBuzz"]
```

---

## 02. Algorithmic Approach

Both implementations use a **single-pass iteration with conditional divisibility checks**.

The algorithm processes every integer in the range `[1, n]` and determines its corresponding output.

**Execution Logic:**

1. Initialize an empty result list.
2. Iterate from `1` through `n`.
3. Check divisibility by both `3` and `5` first.
4. Check divisibility by `3`.
5. Check divisibility by `5`.
6. If none of the conditions match, convert the number into a string.
7. Append the corresponding result and return the list.

**Important:** Checking divisibility by both numbers first prevents multiples of `15` from being incorrectly classified as only `"Fizz"` or `"Buzz"`.

---

## 03. Implementation Details

### Python – List-Based Iteration

- Uses a Python list to maintain the output.
- Applies modulo (`%`) for divisibility checks.
- Uses conditional branching to classify each integer.
- Converts unmatched integers into strings before appending.

### Java – ArrayList-Based Iteration

- Uses `ArrayList<String>` to store the results.
- Uses the modulo operator for divisibility checks.
- Applies an ordered `if-else` structure.
- Converts unmatched integers using `String.valueOf()`.

Both implementations follow the same algorithmic logic and produce identical results.

---

## 04. Execution Trace

**Input:** `n = 15`

| Number | Divisibility Check | Result |
|---:|---|---|
| 1 | Neither | `"1"` |
| 3 | Divisible by 3 | `"Fizz"` |
| 5 | Divisible by 5 | `"Buzz"` |
| 6 | Divisible by 3 | `"Fizz"` |
| 9 | Divisible by 3 | `"Fizz"` |
| 10 | Divisible by 5 | `"Buzz"` |
| 15 | Divisible by 3 and 5 | `"FizzBuzz"` |

**Final Result:** A list containing `n` strings.

---

## 05. Complexity Analysis

Let `n` represent the input integer.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(1)* | O(1)* |
| Output Space | O(n) | O(n) |

**Analysis:**

- Every integer from `1` to `n` is processed exactly once.
- Each iteration performs a constant number of arithmetic and conditional operations.
- The result list stores exactly `n` strings.

*Auxiliary space excludes the required output collection. Actual output storage is O(n).*

---

## 06. Boundary Conditions

| Input | Expected Behavior |
|---|---|
| `n = 1` | Returns `["1"]` |
| `n = 3` | Third element is `"Fizz"` |
| `n = 5` | Fifth element is `"Buzz"` |
| `n = 15` | Fifteenth element is `"FizzBuzz"` |
| `n = 30` | Handles multiple occurrences of all categories |

---

## 07. Technical Concepts

- Modulo Arithmetic
- Conditional Branching
- String Conversion
- List and ArrayList Operations
- Single-Pass Iteration
- Time and Space Complexity

---

## 08. Engineering Perspective

Fizz Buzz is a basic problem, but it demonstrates an important programming principle: **condition ordering matters**.

Checking combined conditions before individual conditions avoids logical conflicts and produces predictable results.

The solution achieves linear execution time with constant auxiliary space, excluding the required output collection.

**Key Takeaway:** Simple conditional logic, correctly ordered, is often the most effective solution.