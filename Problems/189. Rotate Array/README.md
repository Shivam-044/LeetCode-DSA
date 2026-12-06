# 189. Rotate Array

**Difficulty:** Medium  
**Topics:** Array · Math · Two Pointers  
**Core Technique:** Modular Arithmetic & Array Reversal

---

## 🎯 Problem Overview

Given an integer array `nums`, rotate the array to the right by `k` steps, where `k` is non-negative.

The rotation must modify the original array.

### Example 1

**Input:**
```text
nums = [1,2,3,4,5,6,7], k = 3
```

**Output:**
```text
[5,6,7,1,2,3,4]
```

**Explanation:**

The array is rotated three positions to the right:

```text
Original: [1,2,3,4,5,6,7]
After 1:  [7,1,2,3,4,5,6]
After 2:  [6,7,1,2,3,4,5]
After 3:  [5,6,7,1,2,3,4]
```

### Example 2

**Input:**
```text
nums = [-1,-100,3,99], k = 2
```

**Output:**
```text
[3,99,-1,-100]
```

---

## ⚙️ Solution Strategy

Both implementations use different techniques to achieve the same right rotation.

### 🐍 Python – Three Reversals (In-Place)

The Python implementation uses the **Array Reversal Algorithm**, which rotates the array without creating an additional array.

**Algorithm:**

1. Calculate the array length `n`.
2. Reduce `k` using `k %= n` to handle rotations greater than the array length.
3. Reverse the entire array.
4. Reverse the first `k` elements.
5. Reverse the remaining `n-k` elements.

**Key Idea:**

Reversing the entire array moves the last `k` elements to the beginning in reversed order. Reversing both sections restores their original relative order.

### ☕ Java – Temporary Array & Modular Indexing

The Java implementation uses an additional array to store the rotated elements.

**Algorithm:**

1. Calculate the array length `n`.
2. Normalize the rotation count using `k = k % n`.
3. Create a temporary array of size `n`.
4. Place each original element at its rotated position using:

   `temp[(i + k) % n] = nums[i]`

5. Copy the temporary array back into the original array.

**Key Idea:**

Modular arithmetic calculates the destination index of every element while preventing index overflow.

---

## 🔍 Dry Run – Python Approach

**Input:**
```text
nums = [1,2,3,4,5,6,7]
k = 3
```

**Step 1: Reverse the entire array**

```text
[7,6,5,4,3,2,1]
```

**Step 2: Reverse the first `k` elements**

```text
[5,6,7,4,3,2,1]
```

**Step 3: Reverse the remaining elements**

```text
[5,6,7,1,2,3,4]
```

**Final Output:**
```text
[5,6,7,1,2,3,4]
```

---

## ⏱️ Complexity Analysis

Let `n` be the length of the input array.

| Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(1) | O(n) |

**Why?**

- **Python:** Three reversal operations collectively process the array in linear time, using only constant extra space.
- **Java:** The array is traversed twice, but an additional temporary array of size `n` is required.

---

## 🧪 Edge Cases & Boundaries

- **`k = 0`:** The array remains unchanged.
- **`k = n`:** A complete rotation returns the original array.
- **`k > n`:** Use `k % n` to normalize the rotation count.
- **Single Element:** Rotating `[1]` produces `[1]`.
- **Two Elements:** Rotating `[1,2]` by `1` produces `[2,1]`.

---

## 🧠 Concepts Strengthened

- Array Manipulation
- Two Pointers Technique
- In-Place Array Reversal
- Modular Arithmetic
- Temporary Array Usage
- Time and Space Complexity Optimization

---

## 💡 Engineering Insight

**The same problem can have multiple valid solutions with different space requirements.**

The Java approach uses a temporary array for straightforward index mapping, while the Python approach uses three reversals to achieve the rotation in-place.

Both have O(n) time complexity, but the reversal technique reduces auxiliary space from O(n) to O(1).

**Practice Focus:** Array rotation, modular indexing, two pointers, and optimizing auxiliary space.