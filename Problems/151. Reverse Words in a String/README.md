# 151. Reverse Words in a String

**Difficulty:** Medium  
**Topics:** String · Two Pointers · String Manipulation  
**Approaches:** Built-in String Operations (Python) | Reverse Traversal (Java)

## 🎯 Problem Overview

Given a string `s`, reverse the order of its words.

A word is defined as a sequence of non-space characters. The output must:

- Reverse the order of words.
- Contain only a single space between consecutive words.
- Have no leading or trailing spaces.

### Example

**Input:**
```text
"  the sky  is blue  "
```

**Output:**
```text
"blue is sky the"
```

## ⚙️ Solution Strategy

### 🐍 Python — Split and Join

Uses Python's built-in string operations to simplify word extraction and reversal.

1. Use `split()` to separate words and remove extra whitespace.
2. Reverse the word list using slicing `[::-1]`.
3. Use `" ".join()` to combine the reversed words with single spaces.

**Key Concept:** Split → Reverse → Join.

### ☕ Java — Reverse Traversal with StringBuilder

Uses backward traversal to extract words in reverse order without creating an intermediate word array.

1. Initialize a pointer at the end of the string.
2. Skip spaces.
3. Mark the end of the current word.
4. Move backward until the beginning of the word is reached.
5. Append the extracted word to `StringBuilder`.
6. Insert a single space between words.
7. Repeat until the entire string is processed.

**Key Concept:** Backward Traversal + StringBuilder.

## ⏱️ Complexity Analysis

Let `n` represent the length of the input string.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n)` | `O(n)` |
| Auxiliary Space | `O(n)` | `O(n)` |

Both approaches require linear time. Additional memory is used for storing the extracted words or constructing the output string.

## 🧪 Edge Cases Considered

- Leading and trailing spaces
- Multiple consecutive spaces
- Single-word strings
- Strings containing multiple words
- Words of different lengths

## 🧠 Concepts Strengthened

- String Manipulation
- Two-Pointer Traversal
- String Splitting and Joining
- StringBuilder in Java
- Reverse Iteration
- Time and Space Complexity

## 💡 Engineering Insight

**The same problem can have different levels of abstraction.**

Python solves it elegantly through built-in operations, while Java demonstrates how to control string traversal and output construction manually.

Understanding both approaches develops two essential skills: writing expressive code and understanding what happens beneath the abstraction.

---

*Practice Focus: String traversal, whitespace handling, and efficient string construction.*