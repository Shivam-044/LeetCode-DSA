# 4. Median of Two Sorted Arrays

**Difficulty:** Hard  
**Topics:** Array · Binary Search · Divide and Conquer  
**Core Technique:** Binary Search on Partition

---

## 01. Problem Overview

Given two sorted arrays `nums1` and `nums2`, return the median of the two sorted arrays.

The overall run time complexity must be **O(log(m+n))**, where `m` and `n` represent the lengths of the two arrays.

The median is:
- The middle element when the total number of elements is odd.
- The average of the two middle elements when the total number of elements is even.

### Example 1

**Input:**
```text
nums1 = [1,3]
nums2 = [2]
```

**Output:**
```text
2.0
```

**Explanation:**

Combined sorted array: `[1,2,3]`

The middle element is `2`.

### Example 2

**Input:**
```text
nums1 = [1,2]
nums2 = [3,4]
```

**Output:**
```text
2.5
```

**Explanation:**

Combined sorted array: `[1,2,3,4]`

Median = `(2 + 3) / 2 = 2.5`

---

## 02. Algorithmic Approach

Both implementations use **Binary Search on Partitioning**.

Instead of merging both arrays or sorting them again, the algorithm finds the correct partition points that divide the combined elements into two halves.

### Core Concept: Partitioning

Divide both arrays into left and right sections:

```text
nums1 = [1, 3, | 5, 7]
nums2 = [2, 4, | 6, 8]
```

A valid partition must satisfy two conditions:

1. The largest element on the left must be smaller than or equal to the smallest element on the right.

2. The number of elements on the left must equal the number on the right, or contain exactly one additional element when the total length is odd.

The partition conditions are:

```text
left1 <= right2
left2 <= right1
```

### Execution Logic

1. Ensure `nums1` is the smaller array to minimize the binary search range.
2. Calculate the combined length and the required left partition size.
3. Initialize binary search boundaries from `0` to `m`.
4. Calculate partition positions `i` and `j`:

```text
i = (low + high) / 2
j = half - i
```

5. Find the four boundary values:
   - `left1`: Largest value on the left of `nums1`.
   - `right1`: Smallest value on the right of `nums1`.
   - `left2`: Largest value on the left of `nums2`.
   - `right2`: Smallest value on the right of `nums2`.

6. Use negative and positive infinity (or integer minimum and maximum values) to handle empty partitions.
7. Check whether the partition is valid.
8. If valid:
   - Odd total length: Return the maximum left value.
   - Even total length: Return the average of the maximum left and minimum right values.
9. Otherwise, adjust the binary search boundaries and repeat.

---

## 03. Understanding the Partition Condition

A partition is valid when:

```text
left1 <= right2
left2 <= right1
```

These conditions ensure that every element in the left partition is less than or equal to every element in the right partition.

### How Binary Search Moves

| Condition | Action |
|---|---|
| `left1 > right2` | Move the partition in `nums1` to the left. |
| `left2 > right1` | Move the partition in `nums1` to the right. |
| Both conditions satisfied | Correct partition found. |

**Why search the smaller array?**

Binary search requires fewer iterations when performed on the smaller array.

This produces the optimal time complexity of:

```text
O(log(min(m, n)))
```

---

## 04. Implementation Details

### Python – Binary Search with Infinite Boundaries

- Swaps the arrays if the first array is larger.
- Uses `float('-inf')` and `float('inf')` to handle partition boundaries.
- Calculates partition positions dynamically.
- Adjusts the search range based on the partition conditions.
- Returns the median according to the combined array length.

**Design Advantage:** Infinite boundary values eliminate the need for separate conditions when a partition reaches an array's beginning or end.

### Java – Binary Search with Integer Boundaries

- Ensures the first array is smaller through recursive swapping.
- Uses `Integer.MIN_VALUE` and `Integer.MAX_VALUE` as boundary sentinels.
- Calculates partition positions using binary search.
- Uses `Math.max()` and `Math.min()` to determine the median.
- Returns a `double` to support both integer and fractional medians.

**Design Advantage:** Fixed integer boundaries provide efficient partition comparisons without requiring additional data structures.

---

## 05. Execution Trace

**Input:**

```text
nums1 = [1,2]
nums2 = [3,4]
```

Combined length:

```text
m = 2
n = 2
half = (2 + 2 + 1) / 2 = 2
```

### Binary Search

Choose the following partition:

```text
nums1 = [1 | 2]
nums2 = [3 | 4]
```

| Boundary | Value |
|---|---:|
| left1 | 1 |
| right1 | 2 |
| left2 | 3 |
| right2 | 4 |

Check the conditions:

```text
left1 <= right2
1 <= 4  → True

left2 <= right1
3 <= 2  → False
```

The partition is invalid.

Move the partition in the smaller array to the right.

### Correct Partition

```text
nums1 = [1, 2 | ]
nums2 = [ | 3, 4]
```

| Boundary | Value |
|---|---:|
| left1 | 2 |
| right1 | +Infinity |
| left2 | -Infinity |
| right2 | 3 |

Both conditions are satisfied.

Since the combined length is even:

```text
Median = (max(2, -Infinity)
        + min(+Infinity, 3)) / 2

       = (2 + 3) / 2

       = 2.5
```

**Final Output:**

```text
2.5
```

---

## 06. Complexity Analysis

Let:
- `m` = Length of the first array.
- `n` = Length of the second array.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(log(min(m,n))) | O(log(min(m,n))) |
| Auxiliary Space | O(1) | O(1) |

**Analysis:**

- Binary search is performed only on the smaller array.
- Each iteration calculates partition boundaries in constant time.
- The search space is reduced by approximately half in every iteration.
- No merged array or additional data structure is created.

**Overall:** O(log(min(m,n))) Time and O(1) Auxiliary Space.

---

## 07. Boundary Conditions

| Scenario | Expected Output |
|---|---:|
| `[1,3]`, `[2]` | 2.0 |
| `[1,2]`, `[3,4]` | 2.5 |
| `[0,0]`, `[0,0]` | 0.0 |
| `[]`, `[1]` | 1.0 |
| `[2]`, `[]` | 2.0 |
| `[1,2,3]`, `[4,5,6]` | 3.5 |

**Important:** Both input arrays cannot be empty, as the problem guarantees at least one element exists.

---

## 08. Technical Concepts

- Binary Search
- Partition-Based Searching
- Sorted Array Properties
- Divide and Conquer
- Boundary Condition Handling
- Infinity and Sentinel Values
- Median Calculation
- Logarithmic Time Optimization

---

## 09. Engineering Perspective

**The most efficient solution is not always the one that processes the data directly. Sometimes, finding the correct division of data is enough.**

A straightforward merge-based approach takes O(m+n) time.

Binary search on partitioning avoids merging entirely by identifying the exact boundaries needed to calculate the median.

This transforms a linear-time problem into a logarithmic-time solution while maintaining constant auxiliary space.

**Key Takeaway:** Binary Search + Correct Partitioning = O(log(min(m,n))) Median Calculation.