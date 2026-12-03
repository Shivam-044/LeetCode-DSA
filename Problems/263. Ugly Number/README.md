# LeetCode 263 – Ugly Number

**Problem:** [263. Ugly Number](https://leetcode.com/problems/ugly-number/)  
**Difficulty:** Easy  
**Topics:** Math, Number Theory

## Problem Description

An ugly number is a positive integer whose prime factors are limited to `2`, `3`, and `5`.

Return `true` if `n` is an ugly number; otherwise, return `false`.

**Note:** `1` is considered an ugly number.

## Examples

```text
Input:  n = 6
Output: true
Explanation: 6 = 2 × 3
```

```text
Input:  n = 14
Output: false
Explanation: 14 = 2 × 7 (7 is not allowed).
```

## Approach: Repeated Division

1. Return `false` if `n <= 0`.
2. Repeatedly divide `n` by `2`, `3`, and `5` whenever divisible.
3. Check the remaining number.
4. Return `true` if the remaining value is `1`; otherwise, return `false`.

## Dry Run

**Input:** `n = 30`

| Operation | Result |
|---|---:|
| 30 / 2 | 15 |
| 15 / 3 | 5 |
| 5 / 5 | 1 |

**Output:** `true`

## Complexity Analysis

- **Time Complexity:** O(log n) – Repeatedly divides the number.
- **Space Complexity:** O(1) – Uses constant extra space.

## Edge Cases

| Input | Output |
|---|---|
| `1` | `true` |
| `30` | `true` |
| `14` | `false` |
| `0` | `false` |
| `-6` | `false` |

## Key Learnings

- Prime factorization.
- Modulo and division operations.
- Repeated division using loops.
- Mathematical problem-solving.

## Final Takeaway

An ugly number contains only `2`, `3`, and `5` as prime factors.

**Core Concept:** Prime Factorization + Repeated Division.