# 2914. Minimum Number of Changes to Make Binary String Beautiful

**Difficulty:** Medium  
**Topics:** String · Greedy · Counting  
**Pattern:** Fixed-Size Pair Processing

---

## 🎯 The Challenge

Given a binary string `s`, make it *beautiful* using the minimum number of character changes.

A string is beautiful if it can be divided into one or more even-length substrings, where every substring contains only `0`s or only `1`s.

Return the minimum number of changes required.

## 🔍 The Core Insight

The key observation is that every valid substring must have an even length.

Therefore, the string can be examined in fixed pairs:

`(s[0], s[1]), (s[2], s[3]), (s[4], s[5]) ...`

- **Matching pair (`00` or `11`):** Already valid. No changes required.
- **Mismatching pair (`01` or `10`):** Exactly one character must be changed.

Thus, the answer is simply the number of mismatching adjacent pairs.

### Example

**Input:** `s = "1001"`

| Pair | Status | Changes |
|---|---|---:|
| `10` | Mismatched | 1 |
| `01` | Mismatched | 1 |

**Output:** `2`

One possible beautiful result is `0000`.

---

## ⚙️ Implementation

### 🐍 Python — Pairwise Traversal

- Initialize a counter `changes = 0`.
- Traverse the string with a step size of `2`.
- Compare each character with the character immediately following it.
- Increment the counter whenever the pair differs.
- Return the total number of required changes.

### ☕ Java — Greedy Counting

- Initialize an integer counter.
- Iterate through the string using `i += 2`.
- Compare `s.charAt(i)` with `s.charAt(i + 1)`.
- Increment the counter for every mismatched pair.
- Return the final count.

**Both implementations use the same greedy strategy.**

---

## 📊 Complexity Breakdown

Let `n` represent the length of the string.

| Metric | Python | Java |
|---|---|---|
| Time Complexity | `O(n)` | `O(n)` |
| Auxiliary