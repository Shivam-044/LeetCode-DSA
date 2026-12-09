# 14. Longest Common Prefix

**Difficulty:** Easy  
**Topics:** String · Array · String Matching  
**Core Technique:** Prefix Comparison & Character-by-Character Traversal

---

## 01. Problem Overview

Given an array of strings `strs`, find the longest common prefix shared by all strings.

If no common prefix exists, return an empty string `""`.

A **prefix** is a sequence of characters that appears at the beginning of a string.

### Example 1

**Input:**
```text
strs = ["flower", "flow", "flight"]
```

**Output:**
```text
"fl"
```

**Explanation:**

All three strings begin with `"fl"`, but their next characters differ.

### Example 2

**Input:**
```text
strs = ["dog", "racecar", "car"]
```

**Output:**
```text
""
```

**Explanation:**

There is no common prefix among the strings.

---

## 02. Algorithmic Approach

The two implementations use different strategies to identify the longest common prefix.

### ☕ Java – Horizontal Scanning (Prefix Reduction)

The Java implementation progressively reduces the initial string until it becomes a common prefix of every string.

**Execution Logic:**

1. Handle empty or null input.
2. Initialize the prefix using the first string.
3. Iterate through the remaining strings.
4. Check whether each string starts with the current prefix using `indexOf(prefix)`.
5. If the prefix does not match at index `0`, remove its last character.
6. Repeat until a match is found.
7. Return an empty string if the prefix becomes empty.
8. Return the remaining common prefix.

**Key Idea:** Start with the longest possible candidate and progressively shorten it until every string matches.

### 🐍 Python – Vertical Scanning (Character Comparison)

The Python implementation compares characters at the same index across all strings.

**Execution Logic:**

1. Handle empty or null input.
2. Iterate through each character of the first string.
3. Store the current character.
4. Compare it with the character at the same position in every remaining string.
5. If a mismatch occurs or a string ends, return the prefix up to that index.
6. If every character matches, return the first string.

**Key Idea:** Compare vertically across strings instead of checking complete prefixes.

---

## 03. Execution Trace

**Input:**
```text
strs = ["flower", "flow", "flight"]
```

### Python – Character-by-Character Comparison

| Index | flower | flow | flight | Result |
|---|---|---|---|---|
| 0 | f | f | f | Match |
| 1 | l | l | l | Match |
| 2 | o | o | i | Mismatch |

The comparison stops at index `2`.

**Final Result:**
```text
"fl"
```

### Java – Prefix Reduction

| String | Current Prefix | Operation |
|---|---|---|
| flower | flower | Initial prefix |
| flow | flow | Shortened until match |
| flight | fl | Shortened until match |

**Final Result:**
```text
"fl"
```

---

## 04. Complexity Analysis

Let:
- `n` = Number of strings.
- `m` = Length of the first string.
- `S` = Total number of characters across all strings.

| Metric | Python | Java |
|---|---|---|
| Time Complexity | O(S) | O(n × m²) conservative worst-case bound |
| Auxiliary Space | O(n) temporary slicing | O(m) for prefix strings |

**Analysis:**

- **Python:** Character comparisons stop at the first mismatch. The `strs[1:]` slicing operation also creates a temporary list.
- **Java:** Prefix reduction may repeatedly perform string searches and create shorter substring objects.
- Both implementations return the same logical result.

---

## 05. Boundary Conditions

| Scenario | Expected Output |
|---|---|
| Empty input array | `""` |
| Single string `["hello"]` | `"hello"` |
| No common prefix | `""` |
| All strings identical | The entire string |
| One string is empty | `""` |
| Different string lengths | Shortest matching prefix |

---

## 06. Technical Concepts

- Horizontal String Scanning
- Vertical Character Comparison
- Prefix Matching
- String Indexing and Substrings
- Conditional Traversal
- Early Termination
- Edge Case Handling

---

## 07. Engineering Perspective

**The longest common prefix problem demonstrates two different ways to approach string comparison.**

Horizontal scanning progressively reduces a candidate prefix, while vertical scanning compares corresponding characters across all strings.

Both approaches avoid unnecessary comparisons once a mismatch is identified.

**Key Takeaway:** Prefix Reduction + Character-by-Character Matching = Efficient Common Prefix Detection.