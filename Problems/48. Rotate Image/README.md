# 48. Rotate Image

**Difficulty:** Medium  
**Topics:** Array · Matrix · Two Pointers  
**Core Technique:** Matrix Transposition + Row Reversal

## 🎯 Problem Overview

Given an `n × n` 2D matrix representing an image, rotate the image **90 degrees clockwise**.

The rotation must be performed in-place, meaning the original matrix must be modified without creating another matrix.

### Example

**Input:**
```text
matrix = [[1,2,3],
          [4,5,6],
          [7,8,9]]
```

**Output:**
```text
[[7,4,1],
 [8,5,2],
 [9,6,3]]
```

## ⚙️ Solution Strategy

Both implementations use the same two-step approach to achieve a clockwise rotation without allocating another matrix.

### 🐍 Python — Transpose + Reverse

1. Find the dimension of the square matrix.
2. Traverse the upper triangular portion of the matrix.
3. Swap `matrix[i][j]` with `matrix[j][i]` to transpose the matrix.
4. Reverse every row using `reverse()`.
5. The resulting matrix represents a 90-degree clockwise rotation.

**Key Concept:** Matrix Transposition + Built-in Row Reversal.

### ☕ Java — Transpose + Two-Pointer Reversal

1. Determine the matrix dimension.
2. Traverse the upper triangular portion of the matrix.
3. Swap elements across the main diagonal using a temporary variable.
4. For each row, initialize `left` and `right` pointers.
5. Swap elements from opposite ends of the row.
6. Move both pointers inward until they meet.

**Key Concept:** Matrix Transposition + Two-Pointer Swapping.

## ⏱️ Complexity Analysis

Let `n` represent the number of rows and columns in the square matrix.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n²)` | `O(n²)` |
| Auxiliary Space | `O(1)` | `O(1)` |

**Why?**
- Transposition processes approximately half of the matrix elements.
- Reversing all rows takes `O(n²)` time.
- Both operations modify the original matrix directly.
- No additional matrix or data structure is created.

## 🧪 Edge Cases Considered

- Single-element matrix (`1 × 1`)
- Two-dimensional matrix (`2 × 2`)
- Odd-sized square matrices
- Even-sized square matrices
- Matrices containing negative numbers
- Matrices containing repeated values

## 🧠 Concepts Strengthened

- Two-Dimensional Arrays
- Matrix Traversal
- Matrix Transposition
- Two-Pointer Technique
- In-Place Algorithms
- Element Swapping
- Space Complexity Optimization

## 💡 Engineering Insight

**A complex matrix transformation can often be decomposed into simpler operations.**

Instead of calculating and placing every element at its rotated position, this solution performs two fundamental transformations:

**Transpose → Reverse Each Row → 90° Clockwise Rotation**

This reduces implementation complexity while maintaining optimal `O(n²)` time and `O(1)` auxiliary space.

---

*Practice Focus: Matrix manipulation, coordinate transformations, and in-place algorithm design.*