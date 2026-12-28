# 3. Longest Substring Without Repeating Characters

**Difficulty:** Medium  
**Topics:** String · Hash Table · Sliding Window  
**Core Technique:** Sliding Window & Last Seen Index Tracking

---

## 01. Problem Overview

Given a string `s`, find the length of the longest substring without repeating characters.

A **substring** is a contiguous sequence of characters within a string.

Return the maximum length of such a substring.

### Example 1

**Input:**
```text
s = "abcabcbb"
```

**Output:**
```text
3
```

**Explanation:**

The longest substring without repeating characters is `"abc"`.

Length = `3`.

### Example 2

**Input:**
```text
s = "bbbbb"
```

**Output:**
```text
1
```

**Explanation:**

Every character is identical. The longest valid substring is `"b"`.

### Example 3

**Input:**
```text
s = "pwwkew"
```

**Output:**
```text
3
```

**Explanation:**

The longest substring is `"wke"`.

Length = `3`.

---

## 02. Algorithmic Approach

Both implementations use the **Sliding Window Technique with Last Seen Index Tracking**.

Instead of generating every possible substring, the algorithm maintains a dynamic window containing only unique characters.

### Execution Logic

1. Initialize two pointers:
   - `left`: Starting position of the current window.
   - `right`: Ending position of the current window.
2. Maintain a data structure that records the last known index of each character.
3. Traverse the string using the `right` pointer.
4. Check whether the current character has appeared inside the active window.
5. If it has:
   - Move `left` to one position after its previous occurrence.
6. Update the character's latest index.
7. Calculate the current window length:

```text
current_length = right - left + 1
```

8. Update the maximum length.
9. Return the maximum length after traversal.

### Core Sliding Window Condition

```text
if last_index[char] >= left:
    left = last_index[char] + 1
```

**Why is this important?**

The condition ensures that the window moves forward only when a repeated character exists inside the current window.

A previous occurrence outside the window does not affect the current substring.

---

## 03. Implementation Details

### Java – Fixed-Size Last Index Array

- Uses an integer array of size `128` to track character positions.
- Initializes every position to `-1`.
- Uses ASCII character values as array indices.
- Updates the left pointer whenever a repeated character appears inside the current window.
- Uses `Math.max()` to maintain the longest substring length.

**Design Advantage:** Constant auxiliary space because the character-tracking array has a fixed size.

### Python – Dictionary-Based Character Tracking

- Uses a dictionary to store each character's latest index.
- Checks whether a character already exists in the dictionary.
- Updates the left pointer when the previous occurrence is inside the active window.
- Stores the latest character position.
- Maintains the maximum window length.

**Design Advantage:** Dynamic character tracking without requiring a predefined character range.

---

## 04. Execution Trace

**Input:**
```text
s = "abcabcbb"
```

| Iteration | Character | Left | Right | Current Window | Max Length |
|---|---|---:|---:|---|---:|
| 1 | a | 0 | 0 | a | 1 |
| 2 | b | 0 | 1 | ab | 2 |
| 3 | c | 0 | 2 | abc | 3 |
| 4 | a | 1 | 3 | bca | 3 |
| 5 | b | 2 | 4 | cab | 3 |
| 6 | c | 3 | 5 | abc | 3 |
| 7 | b | 5 | 6 | cb | 3 |
| 8 | b | 7 | 7 | b | 3 |

**Final Output:**
```text
3
```

The maximum valid window length is `3`.

---

## 05. Complexity Analysis

Let `n` represent the length of the input string.

| Complexity Metric | Java | Python |
|---|---|---|
| Time Complexity | O(n) | O(n) average |
| Auxiliary Space | O(1) | O(min(n, Σ)) |

**Analysis:**

- Every character is processed once.
- Each character lookup and index update takes O(1) time on average.
- The left pointer only moves forward and never moves backward.
- Java uses a fixed-size array of 128 elements.
- Python uses a dictionary containing the characters encountered.

`Σ` represents the size of the possible character set.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---:|
| `"abcabcbb"` | 3 |
| `"bbbbb"` | 1 |
| `"pwwkew"` | 3 |
| `""` | 0 |
| `"abcdef"` | 6 |
| `"abba"` | 2 |
| `"dvdf"` | 3 |

---

## 07. Technical Concepts

- Sliding Window Technique
- Two Pointers
- Hash Map / Dictionary
- Character Index Tracking
- Fixed-Size Frequency Arrays
- Dynamic Window Adjustment
- Efficient String Traversal
- Constant-Time Lookups

---

## 08. Engineering Perspective

**The key to optimizing substring problems is maintaining useful information instead of repeatedly checking previous elements.**

A brute-force approach would generate multiple substrings and check each for duplicate characters.

The sliding window approach eliminates this repeated work by remembering the last position of each character.

Moving the left pointer directly to the position after a repeated character allows the window to remain valid without restarting the traversal.

Both implementations achieve linear-time performance.

**Key Takeaway:** Sliding Window + Last Seen Index = O(n) Longest Unique Substring Detection.