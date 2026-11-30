# LeetCode 141 – Linked List Cycle

**LeetCode Problem:** [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)  
**Difficulty:** Easy  
**Topics:** Linked List, Two Pointers, Hash Table

## Problem Description

Given the head of a linked list, determine whether the linked list contains a cycle.

A cycle exists when a node's `next` pointer points back to a previously visited node, creating a loop in the linked list.

Return `true` if a cycle exists; otherwise, return `false`.

## Examples

**Example 1:**
```text
Input:  head = [3,2,0,-4], pos = 1
Output: true

Explanation:
The tail connects to the node at index 1,
creating a cycle.
```

**Example 2:**
```text
Input:  head = [1,2], pos = 0
Output: true

Explanation:
The tail connects to the first node.
```

**Example 3:**
```text
Input:  head = [1], pos = -1
Output: false

Explanation:
There is no cycle in the linked list.
```

## Approaches Used

### 1. C – Visited Node Marking

The C implementation uses a visited-marker technique.

- Traverse the linked list using a pointer.
- Mark each visited node by replacing its value with `INT_MIN`.
- If a node already contains `INT_MIN`, it has been visited before, indicating a cycle.
- Return `false` if the pointer reaches `NULL`.

**Note:** This approach modifies the original linked list. It relies on `INT_MIN` being outside the permitted node-value range.

### 2. Python & Java – Floyd's Cycle Detection Algorithm

The Python and Java implementations use Floyd's Tortoise and Hare Algorithm.

It uses two pointers:

- **Slow Pointer:** Moves one node at a time.
- **Fast Pointer:** Moves two nodes at a time.

**Algorithm:**

1. Initialize both pointers at the head.
2. Move the slow pointer one step forward.
3. Move the fast pointer two steps forward.
4. If both pointers meet, a cycle exists.
5. If the fast pointer reaches the end, no cycle exists.

**Why does it work?**

When a cycle exists, the fast pointer eventually catches up with the slow pointer inside the loop. If no cycle exists, the fast pointer eventually reaches `NULL` or `None`.

## Dry Run

**Input:**
```text
head = [3, 2, 0, -4]
pos = 1
```

The tail connects back to the node containing `2`.

| Iteration | Slow Pointer | Fast Pointer | Status |
|---|---|---|---|
| Initial | 3 | 3 | Start |
| 1 | 2 | 0 | Not equal |
| 2 | 0 | 2 | Not equal |
| 3 | -4 | -4 | Cycle detected |

**Output:** `true`

## Complexity Analysis

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| C – Visited Marker | O(n) | O(1) |
| Python – Floyd's Algorithm | O(n) | O(1) |
| Java – Floyd's Algorithm | O(n) | O(1) |

Where `n` represents the number of nodes in the linked list.

## Edge Cases

| Scenario | Expected Output |
|---|---|
| Empty linked list | `false` |
| Single node without a cycle | `false` |
| Single node pointing to itself | `true` |
| Two nodes forming a cycle | `true` |
| Multiple nodes without a cycle | `false` |

## Key Learnings

- Understanding linked list structures and pointers.
- Detecting cycles in linked lists.
- Applying Floyd's Tortoise and Hare Algorithm.
- Understanding pointer movement and traversal.
- Comparing visited-marker and two-pointer approaches.
- Achieving O(n) time complexity with O(1) auxiliary space.

## Final Takeaway

Floyd's Cycle Detection Algorithm provides an efficient way to detect cycles without modifying the linked list or requiring additional data structures.

**Core Concept:** Slow and Fast Pointers – If both pointers meet, a cycle exists.