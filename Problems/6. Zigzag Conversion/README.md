# 6. Zigzag Conversion

**Difficulty:** Medium  
**Topics:** String · Simulation  
**Core Technique:** Directional Traversal & Row-Based String Construction

---

## 01. Problem Overview

The string `s` is written in a zigzag pattern across a given number of rows and then read row by row to produce the converted string.

Given a string `s` and an integer `numRows`, return the converted string.

### Example 1

**Input:**
```text
s = "PAYPALISHIRING"
numRows = 3
```

**Output:**
```text
"PAHNAPLSIIGYIR"
```

**Zigzag Pattern:**
```text
P   A   H   N
A P L S I I G
Y   I   R
```

**Explanation:**

Reading each row from left to right produces:

```text
Row 1: PAHN
Row 2: APLSIIG
Row 3: YIR

Result: PAHNAPLSIIGYIR
```

### Example 2

**Input:**
```text
s = "PAYPALISHIRING"
numRows = 4
```

**Output:**
```text
"PINALSIGYAHRPI"
```

**Zigzag Pattern:**
```text
P     I    N
A   L S  I G
Y A   H R
P     I
```

### Example 3

**Input:**
```text
s = "A"
numRows = 1
```

**Output:**
```text
"A"
```

---

## 02. Algorithmic Approach

Both implementations use **Row-Based Simulation with Direction Switching**.

Instead of calculating the final position of every character directly, the algorithm simulates the movement through the rows.

### Execution Logic

1. Handle special cases:
   - If `numRows == 1`, return the original string.
   - If `numRows >= len(s)`, return the original string.
2. Create a separate collection for each row.
3. Initialize the current row at index `0`.
4. Traverse every character in the string.
5. Append the current character to its corresponding row.
6. Change direction when reaching:
   - The first row: move downward.
   - The last row: move upward.
7. Continue until all characters have been assigned.
8. Concatenate all rows in order and return the result.

### Core Movement Pattern

```text
Direction: Downward ↓

Row 0
  ↓
Row 1
  ↓
Row 2
  ↓
Row 3
  ↑
Row 2
  ↑
Row 1
  ↑
Row 0
```

The direction reverses whenever the traversal reaches the top or bottom row.

---

## 03. Implementation Details

### ☕ Java – StringBuilder Array

- Uses an array of `StringBuilder` objects to represent individual rows.
- Initializes a separate builder for every row.
- Uses a `step` variable to control movement direction (`+1` or `-1`).
- Appends each character to the current row.
- Combines all row builders into a final `StringBuilder`.

**Design Advantage:** `StringBuilder` efficiently handles repeated string appending without creating unnecessary intermediate strings.

### 🐍 Python – Nested Lists & Direction Flag

- Uses a list of lists to represent individual rows.
- Maintains `current_row` to track the active row.
- Uses a boolean variable `going_down` to control traversal direction.
- Changes direction whenever the first or last row is reached.
- Uses `"".join()` to combine characters within each row and then combine all rows.

**Design Advantage:** Separates character placement from final string construction using simple list operations.

---

## 04. Execution Trace

**Input:**
```text
s = "PAYPALISHIRING"
numRows = 3
```

| Character | Current Row | Direction |
|---|---:|---|
| P | 0 | Down |
| A | 1 | Down |
| Y | 2 | Up |
| P | 1 | Up |
| A | 0 | Down |
| L | 1 | Down |
| I | 2 | Up |
| S | 1 | Up |
| H | 0 | Down |
| I | 1 | Down |
| R | 2 | Up |
| I | 1 | Up |
| N | 0 | Down |
| G | 1 | Down |

### Final Row Construction

```text
Row 0: PAHN
Row 1: APLSIIG
Row 2: YIR
```

**Final Output:**
```text
"PAHNAPLSIIGYIR"
```

---

## 05. Complexity Analysis

Let:
- `n` = Length of the input string.
- `r` = Number of rows.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(n) | O(n) |

**Analysis:**

- Every character is visited exactly once.
- Each character is appended to one row.
- Final concatenation processes all characters once.
- Row collections store all `n` characters.
- No sorting or nested traversal is required.

**Overall:** O(n) Time and O(n) Auxiliary Space.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---|
| `"A"`, numRows = 1 | `"A"` |
| `"ABC"`, numRows = 1 | `"ABC"` |
| `"ABC"`, numRows = 3 | `"ABC"` |
| `"PAYPALISHIRING"`, numRows = 3 | `"PAHNAPLSIIGYIR"` |
| `"PAYPALISHIRING"`, numRows = 4 | `"PINALSIGYAHRPI"` |
| `"ABCD"`, numRows = 2 | `"ACBD"` |

---

## 07. Technical Concepts

- String Manipulation
- Row-Based Data Organization
- Directional Traversal
- Simulation
- Dynamic String Construction
- StringBuilder (Java)
- Nested Lists (Python)
- Boundary Condition Handling

---

## 08. Engineering Perspective

**Not every string transformation requires complex indexing or mathematical position calculations.**

The zigzag pattern can be reproduced directly by simulating movement between rows.

A simple direction indicator determines where each character belongs, while separate row collections preserve the required ordering.

Java uses `StringBuilder` for efficient string construction, whereas Python uses nested lists and the `join()` operation.

Both approaches achieve linear time complexity.

**Key Takeaway:** Row Simulation + Direction Switching = O(n) Zigzag String Conversion.