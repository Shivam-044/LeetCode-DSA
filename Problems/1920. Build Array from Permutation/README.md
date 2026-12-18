# 1920. Build Array from Permutation

**Difficulty:** Easy  
**Topics:** Array · Simulation  
**Core Technique:** Index Mapping & In-Place Encoding

---

## 01. Problem Overview

Given a zero-indexed permutation array `nums`, construct an array `ans` of the same length where:

```text
ans[i] = nums[nums[i]]
```

Return the resulting array.

A permutation contains every integer from `0` to `n-1` exactly once.

### Example 1

**Input:**
```text
nums = [0,2,1,5,3,4]
```

**Output:**
```text
[0,1,2,4,5,3]
```

**Explanation:**

| Index (i) | nums[i] | nums[nums[i]] |
|---|---:|---:|
| 0 | 0 | 0 |
| 1 | 2 | 1 |
| 2 | 1 | 2 |
| 3 | 5 | 4 |
| 4 | 3 | 5 |
| 5 | 4 | 3 |

---

## 02. Algorithmic Approach

The two implementations use different memory optimization strategies.

### ☕ Java – Direct Index Mapping

The Java implementation uses an additional array to store the calculated values.

**Execution Logic:**

1. Calculate the length `n` of the input array.
2. Create a new array `ans` of size `n`.
3. Iterate through the original array.
4. Calculate `nums[nums[i]]` for each index.
5. Store the result at `ans[i]`.
6. Return the constructed array.

**Key Idea:** Use the current element as an index to access another element in the original array.

### 🐍 Python – In-Place Encoding

The Python implementation avoids creating an additional array by encoding two values into a single integer.

It uses the following mathematical relationship:

```text
encoded_value = original_value + n * new_value
```

**Execution Logic:**

1. Store the original array length `n`.
2. Traverse the array and encode the original and calculated values together.
3. Use modulo (`% n`) to retrieve the original value even if the referenced position has already been modified.
4. Traverse the array again.
5. Use integer division (`// n`) to extract the encoded result.
6. Return the modified array.

**Key Idea:** Store both the original and transformed values in the same array element, then extract the transformed values in a second pass.

---

## 03. Understanding In-Place Encoding

The Python implementation uses two mathematical operations:

| Operation | Purpose |
|---|---|
| `% n` | Retrieves the original value |
| `// n` | Extracts the newly encoded value |

During the first pass:

```text
nums[i] = original_value + n * new_value
```

Because every original value is between `0` and `n-1`, modulo `n` recovers the original value.

After encoding every element, integer division by `n` extracts the required result.

**Important:** This technique works because the problem guarantees that every array value is within the range `[0, n-1]`.

---

## 04. Execution Trace

**Input:**
```text
nums = [0,2,1,5,3,4]
n = 6
```

### Phase 1: Encode Both Values

| Index | Original Value | New Value | Encoded Value |
|---|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 2 | 1 | 8 |
| 2 | 1 | 2 | 13 |
| 3 | 5 | 4 | 29 |
| 4 | 3 | 5 | 33 |
| 5 | 4 | 3 | 22 |

Encoded array:

```text
[0,8,13,29,33,22]
```

### Phase 2: Extract the New Values

Divide every element by `n = 6` using integer division:

```text
[0,1,2,4,5,3]
```

**Final Output:**
```text
[0,1,2,4,5,3]
```

---

## 05. Complexity Analysis

Let `n` represent the length of the input array.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(1) | O(1) |
| Additional Array | No | Yes, O(n) |

**Analysis:**

- Both implementations process the array in linear time.
- Java creates a separate result array of size `n`.
- Python modifies the original array and uses only a constant number of additional variables.
- Python requires two traversals but avoids additional array allocation.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---|
| `[0]` | `[0]` |
| `[0,1]` | `[0,1]` |
| `[1,0]` | `[0,1]` |
| `[0,2,1,5,3,4]` | `[0,1,2,4,5,3]` |
| `[4,5,0,1,2,3]` | `[2,3,4,5,0,1]` |

---

## 07. Technical Concepts

- Array Index Mapping
- Nested Array Access
- In-Place Modification
- Mathematical Encoding
- Modulo Arithmetic
- Integer Division
- Space Complexity Optimization

---

## 08. Engineering Perspective

**Memory optimization can sometimes be achieved through mathematical encoding rather than additional data structures.**

The Java implementation prioritizes simplicity and readability through a separate result array.

The Python implementation takes a more space-efficient approach by storing both original and transformed values in the same memory location.

Both achieve O(n) time complexity, but the Python approach reduces auxiliary space to O(1).

**Key Takeaway:** Index Mapping + Mathematical Encoding = Efficient Array Transformation with O(1) Auxiliary Space.