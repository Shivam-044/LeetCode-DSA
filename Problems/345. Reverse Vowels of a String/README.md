# 345. Reverse Vowels of a String

**Difficulty:** Easy  
**Topics:** String · Two Pointers · Array Manipulation  
**Core Technique:** Two-Pointer Swapping

## 🎯 Problem Overview

Given a string `s`, reverse only the vowels in the string and return the resulting string.

All other characters must remain in their original positions.

Vowels include: `a, e, i, o, u` (both uppercase and lowercase).

### Example

**Input:**
```text
"hello"
```

**Output:**
```text
"holle"
```

## ⚙️ Solution Strategy

Both implementations use the **Two-Pointer Technique** to locate and swap vowels from opposite ends of the string.

### 🐍 Python — Two Pointers with Set

1. Create a set containing uppercase and lowercase vowels.
2. Convert the string into a mutable character list.
3. Initialize two pointers at opposite ends.
4. Move the left pointer until it finds a vowel.
5. Move the right pointer until it finds a vowel.
6. Swap the two vowels and move both pointers inward.
7. Join the character list and return the result.

**Key Concept:** Set-based vowel detection + Two-Pointer Swapping.

### ☕ Java — Two Pointers with Character Array

1. Store all vowels in a string.
2. Convert the input into a character array using `toCharArray()`.
3. Initialize left and right pointers.
4. Use `indexOf()` to identify vowels while moving both pointers inward.
5. Swap the vowels using a temporary variable.
6. Convert the modified character array back into a string.

**Key Concept:** Character Array + Two-Pointer Swapping.

## ⏱️ Complexity Analysis

Let `n` represent the length of the input string.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n)` | `O(n)` |
| Auxiliary Space | `O(n)` | `O(n)` |

**Why?**
- Each pointer traverses the string at most once.
- Python uses a mutable character list.
- Java uses a character array to perform in-place swaps within the array.

## 🧪 Edge Cases Considered

- Strings without vowels
- Strings containing only vowels
- Single-character strings
- Mixed uppercase and lowercase vowels
- Repeated vowels
- Empty strings

## 🧠 Concepts Strengthened

- Two-Pointer Technique
- String Manipulation
- Set-Based Lookup
- Character Arrays
- Swapping Elements
- Mutable vs Immutable Strings

## 💡 Engineering Insight

**Move the pointers intelligently instead of processing every character unnecessarily.**

The two-pointer technique identifies only the positions that need modification, leaving consonants and other characters untouched.

An important optimization principle: **When only selected elements need changing, avoid rebuilding or rearranging the entire data structure unnecessarily.**

---

*Practice Focus: Mastering Two-Pointer Traversal and selective element swapping.*