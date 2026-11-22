# 628. Maximum Product of Three Numbers

**Difficulty:** Easy  
**Topics:** Array · Sorting · Greedy  
**Core Technique:** Sorting + Optimal Candidate Selection

## 🎯 Problem Overview

Given an integer array `nums`, find three numbers whose product is maximum and return that product.

The array may contain negative numbers, so simply selecting the three largest elements is not always optimal.

### Example

**Input:**
```text
nums = [1,2,3,4]
```

**Output:**
```text
24
```

## ⚙️ Solution Strategy

Both implementations use sorting to identify the two possible maximum-product combinations.

1. Sort the array in ascending order.
2. Calculate the product of the three largest elements:
   `nums[n-1] × nums[n-2] × nums[n-3]`
3. Calculate the product of the two smallest elements and the largest element:
   `nums[0] × nums[1] × nums[n-1]`
4. Return the maximum of these two products.

**Key Concept:** Negative numbers can produce a positive product when multiplied together.

## ⏱️ Complexity Analysis

Let `n` represent the number of elements in the array.

| Complexity | Python | Java |
|---|---|---|
| Time | `O(n log n)` | `O(n log n)` |
| Sorting Space | Implementation-dependent | Implementation-dependent |

Both implementations sort the original array in-place at the language API level and evaluate only two candidate combinations.

## 🧠 Concepts Strengthened

- Array Sorting
- Greedy Reasoning
- Negative Number Handling
- Candidate Comparison
- Mathematical Optimization

## 💡 Engineering Insight

**The maximum does not always come from the three largest values.**

Two large negative numbers can produce a positive product greater than the product of the three largest elements.

By evaluating just two candidate combinations, the algorithm handles both positive and negative values efficiently.

---

*Practice Focus: Greedy reasoning, sorting, and identifying optimal candidates.*