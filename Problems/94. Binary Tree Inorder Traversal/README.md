# 94. Binary Tree Inorder Traversal

**Difficulty:** Easy  
**Topics:** Binary Tree, DFS, Stack, Tree Traversal  
**Approaches:** Recursive DFS (C) | Iterative Stack (Python)

## Problem Overview

Given the root of a binary tree, return the inorder traversal of its nodes' values.

Inorder traversal follows the sequence:

**Left → Root → Right**

For example:

```text
        1
         \
          2
         /
        3
```

**Output:**
```text
[1, 3, 2]
```

## Approach 1: Recursive DFS (C)

The C implementation uses recursion to perform inorder traversal.

### Algorithm

1. Check whether the current node is `NULL`. If so, return.
2. Recursively traverse the left subtree.
3. Store the current node's value in the result array.
4. Recursively traverse the right subtree.
5. Return the result array and update `returnSize`.

### Key Concept

Recursion naturally follows the inorder traversal sequence: Left → Root → Right.

## Approach 2: Iterative Traversal using Stack (Python)

The Python implementation uses an explicit stack instead of recursion.

### Algorithm

1. Initialize an empty result list and stack.
2. Start from the root node.
3. Push nodes onto the stack while moving towards the leftmost node.
4. Pop the top node and add its value to the result.
5. Move to its right subtree.
6. Repeat until both the current node and stack are empty.
7. Return the result.

### Key Concept

The stack stores nodes whose left subtrees have been explored but which have not yet been processed.

## Complexity Analysis

Let `n` be the total number of nodes and `h` be the height of the binary tree.

| Complexity | C (Recursive) | Python (Iterative) |
|---|---|---|
| Time | `O(n)` | `O(n)` |
| Auxiliary Space | `O(h)` | `O(h)` |

- **Time Complexity:** Every node is visited exactly once.
- **Space Complexity:** The recursion call stack or explicit stack can hold up to `O(h)` nodes.

In the worst case of a completely skewed tree, auxiliary space becomes `O(n)`. For a balanced tree, it is `O(log n)`.

## Implementations

- **C:** `solution.c`
- **Python:** `solution.py`

## Key Concepts Learned

- Binary Tree Traversal
- Inorder Traversal
- Depth-First Search (DFS)
- Recursive Problem Solving
- Iterative Algorithms
- Stack Data Structure
- Tree Structure and Node Pointers

## Important Observation

Both implementations produce the same inorder sequence but use different techniques:

- **C:** Uses recursion and the function call stack.
- **Python:** Uses an explicitly managed stack to avoid recursive function calls.

Both approaches achieve `O(n)` time complexity.

---

**Core Takeaway:** Inorder traversal visits every node in the order Left → Root → Right. Understanding both recursive and iterative implementations builds a strong foundation for solving binary tree problems.