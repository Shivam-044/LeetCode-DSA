# 242. Valid Anagram

**Difficulty:** Easy  
**Topics:** String · Hash Table · Array · Counting  
**Core Technique:** Character Frequency Counting

## 🎯 Problem Overview

Given two strings `s` and `t`, determine whether `t` is an anagram of `s`.

An anagram is formed by rearranging the characters of another string, using every character exactly the same number of times.

Return `true` if the strings are anagrams; otherwise, return `false`.

### Example

**Input:**
```text
s = "anagram"
t = "nagaram"
```

**Output:**
```text
true
```

## ⚙️ Solution Strategy

Both implementations use a **Frequency Counting Approach** with a fixed-size array of 26 elements.

### 🐍 Python — Character Frequency Array

1. Check whether both strings have equal lengths.
2. Initialize an array of 26 zeros, representing lowercase English letters.
3. Traverse both strings simultaneously.
4. Increment the frequency of each character in `s`.
5. Decrement the frequency of the corresponding character in `t`.
6. Check whether all frequency values are zero.
7. Return `True` if every frequency matches; otherwise, return `False`.

**Key Concept:** ASCII-Based Indexing + Frequency Balancing.

### ☕ Java — Character Frequency Array

1. Compare the lengths of both strings.
2. Create an integer array of size 26.
3. Increment the count for characters from `s`.
4. Decrement the count for corresponding characters from `t`.
5. Iterate through the frequency array.
6. Return `false` if any count is non-zero.
7. Otherwise, return `true`.

**Key Concept:** Fixed-Size Array + Character Frequency Mapping.

## ⏱️ Complexity Analysis

Let `n` represent the length of each string.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n)` | `O(n)` |
| Auxiliary Space | `O(1)` | `O(1)` |

**Why?**
- Each string is traversed once.
- The frequency array always contains exactly 26 elements.
- No sorting or additional data structures are required.

## 🧪 Edge Cases Considered

- Both strings are empty.
- Strings have different lengths.
- Both strings contain identical characters.
- Characters appear in different orders.
- Characters have different frequencies.
- Single-character strings.

## 🧠 Concepts Strengthened

- Hash Table Fundamentals
- Frequency Counting
- Character Encoding (`ord()` and `charAt()`)
- Array Index Mapping
- ASCII-Based Character Arithmetic
- Constant Auxiliary Space

## 💡 Engineering Insight

**Frequency comparison eliminates the need for sorting.**

Instead of rearranging both strings and comparing them, the algorithm tracks character frequencies using a fixed-size array.

By incrementing one string's character counts and decrementing the other's, both strings can be validated in a single traversal.

**Core Principle:** When order does not matter but frequency does, think about counting rather than sorting.

---

*Practice Focus: Frequency Arrays, Character Mapping, and Hash Table Fundamentals.*