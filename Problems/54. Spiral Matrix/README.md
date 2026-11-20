# LeetCode 54 — Spiral Matrix

**Difficulty:** Medium  
**Topics:** Array, Matrix, Simulation

**Problem:** [Spiral Matrix – LeetCode 54](https://leetcode.com/problems/spiral-matrix/)

---

## 📌 Problem Description

Given an `m x n` matrix, return all elements of the matrix in spiral order.

The traversal starts from the top-left corner and moves in the following order:

1. Left to Right
2. Top to Bottom
3. Right to Left
4. Bottom to Top

The process continues inward until every element has been visited.

## 💡 Approach — Boundary Traversal

The solution uses four boundary pointers to keep track of the unvisited portion of the matrix:

| Boundary | Purpose |
|---|---|
| `top` | First unvisited row |
| `bottom` | Last unvisited row |
| `left` | First unvisited column |
| `right` | Last unvisited column |

### Algorithm

1. Traverse the top row from left to right, then increment `top`.
2. Traverse the right column from top to bottom, then decrement `right`.
3. If rows remain, traverse the bottom row from right to left, then decrement `bottom`.
4. If columns remain, traverse the left column from bottom to top, then increment `left`.
5. Repeat until `top > bottom` or `left > right`.

The boundary checks prevent duplicate traversal when the remaining matrix contains only one row or one column.

---

## ☕ Java Solution

```java
import java.util.*;

class Solution {
    public List<Integer> spiralOrder(int[][] matrix) {
        List<Integer> result = new ArrayList<>();

        if (matrix == null || matrix.length == 0 || matrix[0].length == 0) {
            return result;
        }

        int top = 0;
        int bottom = matrix.length - 1;
        int left = 0;
        int right = matrix[0].length - 1;

        while (top <= bottom && left <= right) {

            // Traverse top row: Left to Right
            for (int i = left; i <= right; i++) {
                result.add(matrix[top][i]);
            }
            top++;

            // Traverse right column: Top to Bottom
            for (int i = top; i <= bottom; i++) {
                result.add(matrix[i][right]);
            }
            right--;

            // Traverse bottom row: Right to Left
            if (top <= bottom) {
                for (int i = right; i >= left; i--) {
                    result.add(matrix[bottom][i]);
                }
                bottom--;
            }

            // Traverse left column: Bottom to Top
            if (left <= right) {
                for (int i = bottom; i >= top; i--) {
                    result.add(matrix[i][left]);
                }
                left++;
            }
        }

        return result;
    }
}
```

---

## 🐍 Python Solution

```python
class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """

        if not matrix or not matrix[0]:
            return []

        res = []

        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:

            # Traverse top row: Left to Right
            for col in range(left, right + 1):
                res.append(matrix[top][col])
            top += 1

            # Traverse right column: Top to Bottom
            for row in range(top, bottom + 1):
                res.append(matrix[row][right])
            right -= 1

            # Traverse bottom row: Right to Left
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    res.append(matrix[bottom][col])
                bottom -= 1

            # Traverse left column: Bottom to Top
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    res.append(matrix[row][left])
                left += 1

        return res
```

---

## 🧪 Example

**Input:**

```text
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]
```

**Spiral Traversal:**

```text
1 → 2 → 3 → 4
             ↓
5   6 → 7   8
↑       ↓   ↓
9 ← 10 ← 11 12
```

**Output:**

```text
[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
```

---

## ⏱️ Complexity Analysis

Let `m` represent the number of rows and `n` represent the number of columns.

| Complexity | Analysis |
|---|---|
| Time Complexity | **O(m × n)** — Every matrix element is visited exactly once. |
| Auxiliary Space | **O(1)** — Only four boundary variables are used, excluding the result list. |
| Output Space | **O(m × n)** — Stores all matrix elements in the returned list. |

---

## 🎯 Key Learnings

- Two-dimensional array traversal.
- Boundary-based matrix manipulation.
- Simulation of directional movement.
- Handling single-row and single-column edge cases.
- Avoiding duplicate element traversal.

**Core Concept:** Four dynamically changing boundaries make spiral traversal efficient without requiring an additional visited matrix.

---

<p align="center">
  <strong>Consistency beats complexity. Keep solving, keep improving. 🚀</strong>
</p>