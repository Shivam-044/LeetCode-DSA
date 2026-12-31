# 5. Longest Palindromic Substring

**Difficulty:** Medium  
**Topics:** String · Two Pointers · Dynamic Programming  
**Core Technique:** Expand Around Center

---

## 01. Problem Overview

Given a string `s`, return the longest palindromic substring in `s`.

A **palindrome** is a string that reads the same forward and backward.

A substring must contain consecutive characters from the original string.

### Example 1

**Input:**
```text
s = "babad"
```

**Output:**
```text
"bab"
```

**Explanation:**

`"bab"` is a palindrome. `"aba"` is also a valid answer.

### Example 2

**Input:**
```text
s = "cbbd"
```

**Output:**
```text
"bb"
```

**Explanation:**

The substring `"bb"` reads the same forward and backward.

### Example 3

**Input:**
```text
s = "a"
```

**Output:**
```text
"a"
```

---

## 02. Algorithmic Approach

Both implementations use **Expand Around Center**, an efficient technique for finding palindromic substrings.

The key observation is that every palindrome expands outward from its center.

There are two possible palindrome structures:

### Case 1: Odd-Length Palindromes

An odd-length palindrome has one central character.

Examples:

```text
"aba"
"racecar"
"madam"
```

The expansion starts with:

```text
left = i
right = i
```

### Case 2: Even-Length Palindromes

An even-length palindrome has its center between two characters.

Examples:

```text
"abba"
"noon"
"bb"
```

The expansion starts with:

```text
left = i
right = i + 1
```

### Execution Logic

1. Initialize two pointers, `start` and `end`, to track the longest palindrome.
2. Traverse every character in the string.
3. Expand around the current character to check odd-length palindromes.
4. Expand between the current character and the next character to check even-length palindromes.
5. Compare the two palindrome lengths.
6. If a longer palindrome is found, update the starting and ending positions.
7. Return the substring represented by the final boundaries.

### Core Expansion Condition

```text
while left >= 0
  and right < len(s)
  and s[left] == s[right]:

    left -= 1
    right += 1
```

Expansion continues as long as both boundaries remain valid and the corresponding characters match.

When the expansion stops, the palindrome length is:

```text
length = right - left - 1
```

---

## 03. Implementation Details

### Java – Helper Method & Character Expansion

- Uses a separate helper method to expand around a given center.
- Checks both odd-length and even-length palindromes.
- Uses `Math.max()` to select the longer palindrome.
- Maintains the best starting and ending indices.
- Extracts the final substring using `substring()`.

**Design Advantage:** Separating palindrome expansion into a helper method improves readability and avoids duplicated logic.

### Python – Nested Helper Function & Slice Extraction

- Uses a nested function to perform center expansion.
- Checks both possible palindrome centers for every index.
- Calculates the maximum palindrome length.
- Updates the boundaries when a better palindrome is found.
- Extracts the result using Python string slicing.

**Design Advantage:** A nested helper function keeps the expansion logic reusable within the main algorithm.

---

## 04. Execution Trace

**Input:**
```text
s = "babad"
```

The algorithm examines potential centers and expands in both directions.

| Center | Expansion | Palindrome | Length |
|---|---|---|---:|
| 0 | Odd | `"b"` | 1 |
| 1 | Odd | `"bab"` | 3 |
| 2 | Odd | `"aba"` | 3 |
| 3 | Odd | `"a"` | 1 |
| 4 | Odd | `"d"` | 1 |

The longest palindrome has length `3`.

**Final Output:**
```text
"bab"
```

Note: `"aba"` is equally valid. Both implementations may return different answers when multiple longest palindromes exist.

---

## 05. Complexity Analysis

Let `n` represent the length of the input string.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n²) | O(n²) |
| Auxiliary Space | O(1) | O(1) |

**Analysis:**

- Every character is considered as a potential center.
- Both odd-length and even-length expansions are performed.
- Each expansion can take O(n) time in the worst case.
- Only a constant number of pointers and variables are maintained.
- No additional arrays, hash maps, or dynamic programming tables are required.

**Overall:** O(n²) Time and O(1) Auxiliary Space.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---|
| `"a"` | `"a"` |
| `"bb"` | `"bb"` |
| `"babad"` | `"bab"` or `"aba"` |
| `"cbbd"` | `"bb"` |
| `"racecar"` | `"racecar"` |
| `"abcdef"` | Any single character |
| `""` | `""` |

---

## 07. Technical Concepts

- Palindrome Detection
- Expand Around Center
- Two Pointers
- Odd-Length and Even-Length Palindromes
- String Indexing
- Boundary Management
- Substring Extraction
- Quadratic-Time Optimization

---

## 08. Engineering Perspective

**A palindrome's symmetry provides an opportunity to avoid checking every possible substring independently.**

Instead of generating all substrings and verifying each one, the Expand Around Center technique examines possible centers and extends outward while the characters match.

Handling both odd and even centers is essential because palindromes do not always have a single middle character.

This approach achieves O(n²) time complexity with constant auxiliary space, making it a practical solution for this problem.

**Key Takeaway:** Center Expansion + Two-Pointer Traversal = Efficient Longest Palindromic Substring Detection.