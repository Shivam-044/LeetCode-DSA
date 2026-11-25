# 1752. Check if Array Is Sorted and Rotated

**Difficulty:** Easy  
**Topics:** Array · Greedy · Circular Array  
**Pattern:** Circular Traversal + Descending Transition Counting

---

## 🎯 The Challenge

Given an integer array `nums`, determine whether it was originally sorted in non-decreasing order and then rotated some number of positions.

Return `true` if the array satisfies this condition; otherwise, return `false`.

A rotation can also be zero, meaning the original sorted array is unchanged.

### Example

**Input:**
```text
nums = [3, 4, 5, 1, 2]
```

**Output:**
```text
true
```

**Explanation:** The original sorted array `[1, 2, 3, 4, 5]` was rotated to the right.

---

## 🔍 The Core Insight

A sorted array rotated any number of positions can have **at most one descending transition** when viewed as a circular array.

A descending transition occurs when:

\[
nums[i] > nums[(i+1)\bmod n]
\]

The modulo operator connects the last element back to the first, allowing the entire array to be checked in one traversal.

- **Zero descending transitions:** The array is sorted.
- **One descending transition:** The array may be a valid rotation.
- **More than one descending transition:** The array cannot be a sorted rotation.

---

## ⚙️ Implementation

### 🐍 Python — Circular Traversal

1. Initialize a counter `c = 0`.
2. Traverse all array indices.
3. Compare each element with its next circular element.
4. Increment the counter whenever a descending transition is found.
5. Return `False` immediately if the counter exceeds `1`.
6. Otherwise, return `True`.

### ☕ Java — Circular Traversal

1. Initialize `count = 0` and obtain the array length.
2. Iterate through the array using a `for` loop.
3. Use `(i + 1) % n` to access the next element, including the wraparound comparison.
4. Increment the counter for every descending transition.
5. Stop early if more than one transition is detected.
6. Return the final result.

**Both implementations use the same constant-space greedy approach.**

---

## 🧪 Example Walkthrough

Consider:

```text
nums = [3, 4, 5, 1, 2]
```

| Comparison | Result |
|---|---|
| `3 > 4` | No |
| `4 > 5` | No |
| `5 > 1` | Yes — Count = 1 |
| `1 > 2` | No |
| `2 > 3` | No |

Total descending transitions = `1`.

**Output:** `true`

---

## 📊 Complexity Breakdown

Let `n` represent the number of elements in the array.

| Metric | Python | Java |
|---|---|---|
| Time Complexity | `O(n)` | `O(n)` |
| Auxiliary Space | `O(1)` | `O(1)` |
| Traversals | Single Pass | Single Pass |

The algorithm examines each element at most once and uses only a counter and the array length.

---

## 🧠 Why Does This Work?

A sorted array has no descending transition except potentially at the boundary created by rotation.

Rotating the array changes the position of that boundary, but cannot create additional descending transitions.

Therefore, counting descending transitions across the circular array is sufficient to validate the rotation condition.

---

## 💡 Engineering Perspective

**Sometimes, the relationship between adjacent elements reveals the structure of the entire array.**

Instead of sorting the array again or trying every possible rotation, this solution checks one structural property: the number of descending transitions.

The modulo operator makes circular traversal possible without creating a rotated copy.

**Takeaway:** Recognize circular relationships and use local comparisons to validate global ordering.

---

*Pattern to Remember: Circular Arrays · Modulo Arithmetic · Greedy Counting · Early Termination*