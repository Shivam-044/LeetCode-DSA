# 42. Trapping Rain Water

**Difficulty:** Hard  
**Topics:** Array · Two Pointers · Dynamic Programming · Stack  
**Core Technique:** Two Pointers & Running Maximum Boundaries

---

## 01. Problem Overview

Given an integer array `height` representing an elevation map, where each element represents the height of a vertical bar, calculate how much rainwater can be trapped between the bars.

Each bar has a width of `1`.

Return the total amount of trapped water.

### Example 1

**Input:**
```text
height = [0,1,0,2,1,0,1,3,2,1,2,1]
```

**Output:**
```text
6
```

**Explanation:**

The elevation map traps a total of `6` units of rainwater.

### Example 2

**Input:**
```text
height = [4,2,0,3,2,5]
```

**Output:**
```text
9
```

**Explanation:**

The elevation map traps a total of `9` units of rainwater.

---

## 02. Algorithmic Approach

Both implementations use the **Two-Pointer Technique with Running Maximum Boundaries**.

Instead of creating separate arrays to calculate maximum heights from both directions, the algorithm tracks the maximum height encountered from the left and right sides.

### Core Concept

The water trapped at any position depends on the shorter of its two surrounding maximum boundaries.

```text
Water at index i =
min(leftMax, rightMax) - height[i]
```

If the current height is greater than or equal to the corresponding maximum boundary, no water is trapped at that position.

### Execution Logic

1. Initialize two pointers:
   - `left` at the beginning of the array.
   - `right` at the end of the array.
2. Maintain two variables:
   - `leftMax`: Maximum height encountered from the left.
   - `rightMax`: Maximum height encountered from the right.
3. While `left < right`:
   - Compare the heights at both pointers.
   - Process the side with the smaller current height.
4. If processing the left side:
   - Update `leftMax` if the current height is greater.
   - Otherwise, add `leftMax - height[left]` to trapped water.
   - Move the left pointer forward.
5. If processing the right side:
   - Update `rightMax` if the current height is greater.
   - Otherwise, add `rightMax - height[right]` to trapped water.
   - Move the right pointer backward.
6. Return the accumulated water.

### Why Process the Smaller Side?

When `height[left] < height[right]`, the right boundary is tall enough to determine that the left position's trapped water is limited by `leftMax`.

The same logic applies symmetrically when the right height is smaller.

This allows the algorithm to calculate trapped water without knowing the maximum boundaries at every position in advance.

---

## 03. Implementation Details

### Java – Two-Pointer Boundary Tracking

- Uses two pointers starting at opposite ends.
- Maintains `leftMax` and `rightMax` to track maximum boundaries.
- Processes the side with the smaller current height.
- Calculates trapped water incrementally.
- Uses `Math`-free conditional comparisons to update maximum heights.
- Returns the accumulated water.

**Design Advantage:** Avoids additional arrays and calculates the result in a single traversal.

### Python – Two-Pointer Water Accumulation

- Initializes left and right pointers.
- Maintains separate maximum-height variables.
- Compares the current boundary heights.
- Updates the corresponding maximum or adds trapped water.
- Moves the selected pointer inward.
- Returns the total accumulated water.

**Design Advantage:** Uses simple conditional logic and constant extra space.

Both implementations follow the same algorithmic strategy.

---

## 04. Execution Trace

**Input:**
```text
height = [4,2,0,3,2,5]
```

| Step | Left Height | Right Height | Left Max | Right Max | Water Added |
|---|---:|---:|---:|---:|---:|
| 1 | 4 | 5 | 4 | 0 | 0 |
| 2 | 2 | 5 | 4 | 0 | 2 |
| 3 | 0 | 5 | 4 | 0 | 4 |
| 4 | 3 | 5 | 4 | 0 | 1 |
| 5 | 2 | 5 | 4 | 0 | 2 |

**Total Trapped Water:**

```text
2 + 4 + 1 + 2 = 9
```

**Final Output:**
```text
9
```

---

## 05. Complexity Analysis

Let `n` represent the number of elements in the elevation array.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(1) | O(1) |

**Analysis:**

- Each pointer moves only in one direction.
- Every position is processed at most once.
- Maximum boundaries are maintained using two variables.
- No additional arrays, stacks, or data structures are required.

**Overall:** O(n) Time and O(1) Auxiliary Space.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---:|
| `[0,1,0,2,1,0,1,3,2,1,2,1]` | 6 |
| `[4,2,0,3,2,5]` | 9 |
| `[1,2,3,4]` | 0 |
| `[4,3,2,1]` | 0 |
| `[3,3,3,3]` | 0 |
| `[5,0,5]` | 5 |
| `[2,0,2]` | 2 |

---

## 07. Technical Concepts

- Two-Pointer Technique
- Running Maximum Tracking
- Greedy Processing
- Water Level Calculation
- Boundary Comparison
- Single-Pass Traversal
- In-Place Computation
- Auxiliary Space Optimization

---

## 08. Engineering Perspective

**The biggest optimization is knowing which side can be processed safely without calculating every boundary in advance.**

A straightforward approach uses prefix and suffix maximum arrays, requiring O(n) additional space.

The two-pointer technique eliminates those arrays by processing the side with the smaller current boundary and maintaining its maximum height.

This reduces auxiliary space from O(n) to O(1) while preserving linear time complexity.

**Key Takeaway:** Two Pointers + Running Maximum Boundaries = O(n) Time and O(1) Auxiliary Space.