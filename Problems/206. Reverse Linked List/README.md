# LeetCode 206 – Reverse Linked List

**LeetCode Problem:** [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)  
**Difficulty:** Easy  
**Topics:** Linked List, Recursion, Iteration

## Problem Description

Given the head of a singly linked list, reverse the list and return the reversed list's head.

Reversing a linked list means changing the direction of every node's `next` pointer so that the last node becomes the first node.

## Examples

**Example 1:**
```text
Input:  head = [1,2,3,4,5]
Output: [5,4,3,2,1]

Explanation:
The linked list is reversed, making 5
the new head and 1 the last node.
```

**Example 2:**
```text
Input:  head = [1,2]
Output: [2,1]
```

**Example 3:**
```text
Input:  head = []
Output: []
```

## Approaches Used

### 1. [Python](./solution.py) – Recursive Approach

The Python implementation uses recursion to reverse the linked list.

**Algorithm:**

1. Check whether the list is empty or contains only one node. If so, return the head.
2. Recursively reverse the remaining linked list starting from the next node.
3. Connect the next node back to the current node.
4. Set the current node's `next` pointer to `None` to break the original connection.
5. Return the new head of the reversed list.

**Key Concept:** Recursion and reversing node connections while returning from recursive calls.

### 2. [Java](./Solution.java) & [C](./Solution.c) – Iterative Approach

The Java and C implementations use an iterative approach with three pointers:

- **Previous (`prev`):** Tracks the previously processed node.
- **Current (`curr`):** Points to the node currently being processed.
- **Next (`nextNode`):** Temporarily stores the next node to prevent losing the remaining list.

**Algorithm:**

1. Initialize `prev` as `NULL` and `curr` as the head.
2. Store the next node in `nextNode`.
3. Reverse the current node's pointer by connecting it to `prev`.
4. Move `prev` to `curr`.
5. Move `curr` to `nextNode`.
6. Repeat until `curr` becomes `NULL`.
7. Return `prev` as the new head.

**Key Concept:** Iterative pointer manipulation using three pointers.

## Dry Run

**Input:**
```text
head = [1, 2, 3, 4, 5]
```

Initially:

```text
NULL ← 1 → 2 → 3 → 4 → 5 → NULL
```

After reversing all links:

```text
NULL ← 5 ← 4 ← 3 ← 2 ← 1
```

| Iteration | Current Node | Previous Node | Operation |
|---|---:|---:|---|
| 1 | 1 | NULL | Reverse pointer |
| 2 | 2 | 1 | Reverse pointer |
| 3 | 3 | 2 | Reverse pointer |
| 4 | 4 | 3 | Reverse pointer |
| 5 | 5 | 4 | Reverse pointer |

**Final Output:**
```text
[5, 4, 3, 2, 1]
```

## Complexity Analysis

Let `n` be the number of nodes in the linked list.

| Implementation | Time Complexity | Auxiliary Space |
|---|---|---|
| Python (Recursive) | O(n) | O(n) |
| Java (Iterative) | O(n) | O(1) |
| C (Iterative) | O(n) | O(1) |

**Explanation:**

- **Time – O(n):** Every node is visited exactly once.
- **Python Space – O(n):** Recursive calls require stack space proportional to the number of nodes.
- **Java & C Space – O(1):** Only three pointers are used, regardless of the list size.

## Edge Cases

| Input | Expected Output | Explanation |
|---|---|---|
| `[]` | `[]` | Empty linked list |
| `[1]` | `[1]` | Single node |
| `[1,2]` | `[2,1]` | Two nodes |
| `[1,2,3]` | `[3,2,1]` | Multiple nodes |

## Key Learnings

- Understanding singly linked list structures.
- Reversing node connections using pointers.
- Applying recursion to linked list problems.
- Understanding iterative pointer manipulation.
- Using three pointers to reverse a linked list safely.
- Comparing recursive and iterative approaches.
- Understanding time and auxiliary space complexity.

## Final Takeaway

A linked list can be reversed by changing the direction of each node's `next` pointer.

The recursive approach reverses the list through function calls, while the iterative approach uses three pointers to reverse links one by one.

**Core Concept:** Linked List + Pointer Manipulation + Recursion / Iteration.