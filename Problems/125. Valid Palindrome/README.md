# 125. Valid Palindrome

**Difficulty:** Easy  
**Topics:** String · Two Pointers · Character Manipulation  
**Core Technique:** In-place Two-Pointer Traversal

## 🎯 Problem Overview

Given a string `s`, determine whether it is a palindrome after:

- Converting all uppercase letters to lowercase.
- Removing all non-alphanumeric characters.

Return `true` if the resulting string reads identically forward and backward; otherwise, return `false`.

### Examples

| Input | Output |
|---|---|
| `"A man, a plan, a canal: Panama"` | `true` |
| `"race a car"` | `false` |
| `" "` | `true` |

## ⚙️ Solution Strategy

Both implementations use the **Two-Pointer Technique** to validate the string without creating an additional cleaned string.

### 🐍 Python — Two Pointers

1. Initialize `left` and `right` at opposite ends.
2. Skip characters that are not alphanumeric using `isalnum()`.
3. Compare the lowercase versions of both characters.
4. Return `False` if they differ.
5. Move both pointers towards the center.
6. Return `True` if all comparisons pass.

### ☕ Java — Two Pointers

1. Initialize two pointers at the beginning and end.
2. Skip non-alphanumeric characters using `Character.isLetterOrDigit()`.
3. Compare characters using `Character.toLowerCase()`.
4. Return `false` on a mismatch.
5. Move both pointers inward until they meet.

**Key Difference:** Python uses built-in string methods, whereas Java uses the `Character` class for character validation and conversion.

## ⏱️ Complexity Analysis

Let `n` represent the length of the input string.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n)` | `O(n)` |
| Auxiliary Space | `O(1)` | `O(1)` |

**Why?** Each pointer moves through the string at most once. No additional string, array, or collection is created.

## 🧪 Edge Cases Considered

- Empty string
- String containing only spaces or symbols
- Mixed uppercase and lowercase letters
- Strings containing numbers
- Single-character strings
- Palindromes containing punctuation

## 🧠 Concepts Strengthened

- Two-Pointer Pattern
- String Processing
- Character Validation
- Case Normalization
- In-place Traversal
- Constant Auxiliary Space

## 💡 Engineering Insight

**Normalize while traversing instead of normalizing before traversal.**

Rather than creating a new string with all unwanted characters removed, both pointers handle filtering and comparison in a single pass.

This demonstrates an important programming principle: **Reduce unnecessary operations and memory allocations without compromising readability.**

---

*Practice Focus: Mastering the Two-Pointer Pattern — one of the most reusable techniques in string and array problems.*