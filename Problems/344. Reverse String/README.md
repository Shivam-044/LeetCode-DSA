# 344. Reverse String

**Difficulty:** Easy  
**Topics:** String · Array · Two Pointers  
**Core Technique:** In-Place Reversal using Two Pointers

## 🎯 Problem Overview

Given a character array `s`, reverse the array in-place.

The operation must modify the original array without allocating another array for the reversal.

### Example

**Input:**
```text
["h","e","l","l","o"]
```

**Output:**
```text
["o","l","l","e","h"]
```

## ⚙️ Solution Strategy

Both implementations use the **Two-Pointer Technique** to reverse the character array through direct swapping.

### ☕ Java — Two-Pointer Swapping

1. Initialize `left` at index `0` and `right` at the last index.
2. Store the left character in a temporary variable.
3. Swap the characters at both pointers.
4. Move `left` forward and `right` backward.
5. Continue until both pointers meet or cross.

**Key Concept:** Temporary Variable + In-Place Swapping.

### 🐍 Python — Two Pointers

1. Initialize two pointers at opposite ends of the list.
2. Swap characters using Python's multiple-assignment syntax.
3. Move both pointers towards the center.
4. Stop when `left` is no longer smaller than `right`.

**Key Concept:** Simultaneous Assignment + In-Place Modification.

## ⏱️ Complexity Analysis

Let `n` represent the number of characters in the array.

| Complexity | Java | Python |
|---|---|---|
| Time | `O(n)` | `O(n)` |
| Auxiliary Space | `O(1)` | `O(1)` |

**Why?**
- Each character is involved in at most one swap.
- Only two pointers and a temporary variable are used.
- No additional array or list is created.

## 🧪 Edge Cases Considered

- Empty character array
- Single-character array
- Array containing two characters
- Odd-length arrays
- Even-length arrays
- Repeated characters

## 🧠 Concepts Strengthened

- Two-Pointer Technique
- Array Manipulation
- In-Place Algorithms
- Character Swapping
- Simultaneous Assignment
- Auxiliary Space Optimization

## 💡 Engineering Insight

**In-place algorithms reduce unnecessary memory allocation.**

Instead of creating a reversed copy of the input, both implementations rearrange the existing elements through direct swapping.

Python also supports slice-based reversal with `s[:] = s[::-1]`, but this creates a temporary reversed list. The two-pointer approach demonstrates explicit in-place swapping with constant auxiliary space.

---

*Practice Focus: Mastering array reversal and understanding the importance of in-place algorithms.*