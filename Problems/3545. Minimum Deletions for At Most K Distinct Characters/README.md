# 3545. Minimum Deletions for at Most K Distinct Characters

**Difficulty:** Easy  
**Topics:** String · Hash Table · Greedy · Sorting · Counting  
**Core Technique:** Frequency Counting & Greedy Deletion

---

## 01. Problem Overview

Given a string `s` consisting of lowercase English letters and an integer `k`, delete the minimum number of characters so that the resulting string contains **at most `k` distinct characters**.

Return the minimum number of deletions required.

### Example 1

**Input:**
```text
s = "abc"
k = 2
```

**Output:**
```text
1
```

**Explanation:**

- Frequencies: `a = 1, b = 1, c = 1`
- We need to remove one distinct character.
- Removing any one character requires one deletion.

### Example 2

**Input:**
```text
s = "aabb"
k = 2
```

**Output:**
```text
0
```

**Explanation:**

The string already contains exactly two distinct characters. No deletions are needed.

### Example 3

**Input:**
```text
s = "yyyzz"
k = 1
```

**Output:**
```text
2
```

**Explanation:**

Remove both occurrences of `z`, leaving `"yyy"` with only one distinct character.

---

## 02. Algorithmic Approach

Both implementations use **Frequency Counting + Greedy Sorting**.

The objective is to retain the `k` most frequent characters and completely remove the remaining least frequent characters.

### Execution Logic

1. Count the frequency of every character in the string.
2. Store the frequencies in an array or list.
3. Sort the frequencies in ascending order.
4. Determine how many distinct characters must be removed.
5. Sum the frequencies of the least frequent characters.
6. Return the total deletions.

### Why Does Greedy Work?

Deleting only some occurrences of a character does not reduce the number of distinct characters.

Therefore, to eliminate a distinct character, all its occurrences must be deleted.

To minimize the total deletions, remove the characters with the smallest frequencies first.

**Core Observation:**

```text
Characters to remove = Distinct Characters - k

Minimum Deletions =
Sum of the smallest required frequencies
```

If the number of distinct characters is already less than or equal to `k`, the answer is `0`.

---

## 03. Implementation Details

### 🐍 Python – Counter & Frequency Sorting

- Uses `Counter` to calculate character frequencies.
- Extracts and sorts frequency values in ascending order.
- Checks whether the number of distinct characters exceeds `k`.
- Adds the frequencies of the characters that must be removed.
- Returns the minimum deletion count.

**Design Advantage:** Uses only frequencies of characters actually present in the string.

### ☕ Java – Fixed-Size Frequency Array

- Uses an integer array of size `26` for lowercase English letters.
- Counts occurrences using character indexing (`s.charAt(i) - 'a'`).
- Sorts the frequency array.
- Sums the first `26-k` frequencies.
- Returns the total deletions.

**Design Advantage:** Uses a fixed-size array instead of a HashMap.

**Important Observation:** The sorted Java array also contains zero frequencies for characters that do not appear in the string. These zeroes allow the implementation to handle cases where the number of distinct characters is already within the allowed limit without requiring a separate condition.

---

## 04. Execution Trace

**Input:**
```text
s = "yyyzz"
k = 1
```

### Phase 1: Frequency Counting

| Character | Frequency |
|---|---:|
| y | 3 |
| z | 2 |

### Phase 2: Sort Frequencies

```text
Original Frequencies: [3, 2]

Sorted Frequencies:   [2, 3]
```

### Phase 3: Greedy Deletion

There are two distinct characters, but only one is allowed.

```text
Characters to remove = 2 - 1 = 1

Minimum Deletions = 2
```

Remove the character with frequency `2`.

**Remaining String:**
```text
"yyy"
```

**Final Output:**
```text
2
```

---

## 05. Complexity Analysis

Let:
- `n` = Length of the string.
- `d` = Number of distinct characters.
- `σ` = Alphabet size (26).

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n + d log d) | O(n + σ log σ) |
| Auxiliary Space | O(d) | O(σ) |

**Analysis:**

- Frequency counting requires O(n) time.
- Sorting the frequencies requires O(d log d) in Python and O(26 log 26) in Java.
- Summing the required frequencies takes linear time in the frequency array size.
- Both implementations use O(1) auxiliary space with respect to input length because the lowercase alphabet is fixed at 26 characters.

Since `d` and `σ` cannot exceed 26, both implementations effectively run in **O(n) time with O(1) auxiliary space**.

---

## 06. Boundary Conditions

| Scenario | Expected Output |
|---|---:|
| `"abc"`, k = 2 | 1 |
| `"aabb"`, k = 2 | 0 |
| `"yyyzz"`, k = 1 | 2 |
| `"aaaa"`, k = 1 | 0 |
| `"abcdef"`, k = 1 | 5 |
| `"aabbcc"`, k = 1 | 4 |
| `"abc"`, k = 3 | 0 |

---

## 07. Technical Concepts

- Character Frequency Counting
- Hash Table Fundamentals
- Fixed-Size Frequency Arrays
- Greedy Algorithms
- Sorting
- String Manipulation
- Frequency-Based Optimization
- Time and Space Complexity

---

## 08. Engineering Perspective

**The optimal deletion strategy is not based on character order, but on deletion cost.**

Each distinct character has a deletion cost equal to its frequency.

By sorting these costs and removing the smallest ones first, we preserve the most frequently occurring characters while minimizing the total number of deletions.

This is a classic example of how a greedy decision can produce an optimal result.

**Key Takeaway:** Frequency Counting + Greedy Selection + Sorting = Minimum Deletions in O(n) Time for a Fixed Alphabet.