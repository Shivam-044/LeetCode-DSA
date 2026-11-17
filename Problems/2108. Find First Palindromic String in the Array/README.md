# 2108. Find First Palindromic String in the Array

**Difficulty:** Easy  
**Topics:** Array · String · Two Pointers  
**Approach:** Two-Pointer Palindrome Validation

## 📌 Problem Overview

Given an array of strings `words`, return the **first palindromic string** in the array.

A palindrome is a string that reads the same forward and backward.

If no palindrome exists, return an empty string `""`.

## ⚡ Approach

### 🐍 Python — Two Pointers

- Iterate through each word in the array.
- Initialize two pointers: `l` at the beginning and `r` at the end.
- Compare characters while `l < r`.
- If characters differ, the word is not a palindrome.
- Return the first valid palindrome; otherwise, return `""`.

### ☕ Java — Two Pointers with Helper Method

- Iterate through the array of words.
- Use the `isPal()` helper method to validate each word.
- Compare characters from both ends, moving towards the center.
- Return the first palindrome found.

**Key Concept:** Two Pointers — Compare from both ends and move inward.

## ⏱️ Complexity Analysis

Let `n` be the number of words and `L` be the maximum word length.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n × L)` | `O(n × L)` |
| Auxiliary Space | `O(1)` | `O(1)` |

Each word is checked at most once, and palindrome validation takes linear time in the word's length.

## 🧠 Key Concepts Learned

- String Manipulation
- Array Traversal
- Two-Pointer Technique
- Palindrome Validation
- Helper Methods
- Efficient Character Comparison

## 💡 Engineering Insight

A palindrome does not require reversing the entire string.

Comparing characters from opposite ends achieves the same validation in `O(1)` auxiliary space.

**Small optimization, big principle: Solve the problem without creating unnecessary data.**