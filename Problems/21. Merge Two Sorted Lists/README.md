# 21. Merge Two Sorted Lists

**Difficulty:** Easy  
**Topics:** Linked List · Recursion · Two Pointers  
**Core Technique:** Iterative List Traversal & Dummy Node

---

## 01. Problem Overview

You are given the heads of two sorted singly linked lists, `list1` and `list2`.

Merge both lists into one sorted linked list by rearranging their existing nodes and return the head of the merged list.

### Example 1

**Input:**
```text
list1 = [1,2,4]
list2 = [1,3,4]
```

**Output:**
```text
[1,1,2,3,4,4]
```

**Explanation:**

Both lists are traversed simultaneously, selecting the smaller current node at each step.

### Example 2

**Input:**
```text
list1 = []
list2 = [0]
```

**Output:**
```text
[0]
```

---

## 02. Algorithmic Approach

Both implementations use an **Iterative Two-Pointer Approach with a Dummy Node**.

The dummy node acts as a temporary starting point, simplifying the process of building the merged linked list.

**Execution Logic:**

1. Create a dummy node and initialize a current pointer to it.
2. Traverse both linked lists while neither is empty.
3. Compare the values of the current nodes.
4. Connect the smaller node to the merged list.
5. Move the pointer of the list from which the node was selected.
6. Advance the current pointer.
7. Once one list is exhausted, attach the remaining nodes of the other list.
8. Return `dummy.next` as the merged list's actual head.

---

## 03. Implementation Details

### 🐍 Python – Conditional Node Linking

- Uses a dummy node to simplify list construction.
- Compares node values using conditional branching.
- Uses `curr.next` to connect existing nodes.
- Attaches the remaining list using a conditional expression.
- Returns the merged list starting from `dummy.next`.

**Tie Handling:** Selects the node from `list1` when both values are equal.

### ☕ Java – Iterative Pointer Manipulation

- Uses a dummy `ListNode` as the starting reference.
- Maintains a current pointer for constructing the merged list.
- Selects the smaller node from either input list.
- Connects the remaining nodes after one list becomes empty.
- Returns `dummy.next` as the merged head.

**Tie Handling:** Selects the node from `list2` when both values are equal.

Both approaches are correct. The difference only affects the relative order of nodes having equal values.

---

## 04. Execution Trace

**Input:**
```text
list1 = [1,2,4]
list2 = [1,3,4]
```

| Iteration | list1 Value | list2 Value | Selected Node | Merged List |
|---|---:|---:|---:|---|
| 1 | 1 | 1 | 1 (list1) | [1] |
| 2 | 2 | 1 | 1 (list2) | [1,1] |
| 3 | 2 | 3 | 2 (list1) | [1,1,2] |
| 4 | 4 | 3 | 3 (list2) | [1,1,2,3] |
| 5 | 4 | 4 | 4 (list2) | [1,1,2,3,4] |

The first list becomes exhausted. The remaining node from the second list is attached directly.

**Final Result:**
```text
[1,1,2,3,4,4]
```

---

## 05. Complexity Analysis

Let:
- `n` = Number of nodes in the first linked list.
- `m` = Number of nodes in the second linked list.

| Complexity Metric | Python | Java |
|---|---|---|
| Time Complexity | O(n + m) | O(n + m) |
| Auxiliary Space | O(1) | O(1) |

**Analysis:**

- Each node is visited and linked exactly once.
- The remaining nodes are attached without additional traversal.
- Only a dummy node and a constant number of pointers are maintained.
- Existing nodes are reused rather than creating a new node for every element.

---

## 06. Boundary Conditions

| Scenario | Expected Behavior |
|---|---|
| Both lists empty | Returns an empty list |
| First list empty | Returns the second list |
| Second list empty | Returns the first list |
| Equal node values | Handles duplicates correctly |
| Different list lengths | Attaches the remaining nodes |
| Both lists contain identical values | Produces a correctly sorted merged list |

---

## 07. Technical Concepts

- Singly Linked List Manipulation
- Two-Pointer Technique
- Dummy Node Pattern
- Iterative Traversal
- Conditional Node Linking
- Reusing Existing Nodes
- Time and Auxiliary Space Optimization

---

## 08. Engineering Perspective

**A dummy node eliminates unnecessary edge-case handling when constructing linked lists.**

Instead of separately managing the first node and subsequent nodes, the dummy node provides a consistent starting reference.

The two-pointer technique ensures that both sorted lists are merged in a single traversal without requiring an additional array or a complete copy of the nodes.

**Key Takeaway:** Two Sorted Lists + Dummy Node + Iterative Pointer Manipulation = Efficient Merge in O(n + m) Time and O(1) Auxiliary Space.