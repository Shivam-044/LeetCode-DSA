# LeetCode 232 – Implement Queue using Stacks

**LeetCode Problem:** [232. Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/)  
**Difficulty:** Easy  
**Topics:** Stack, Queue, Design

## Problem Description

Implement a First-In-First-Out (FIFO) queue using only two stacks.

The implemented queue should support the following operations:

| Operation | Description |
|---|---|
| `push(x)` | Pushes element `x` to the back of the queue. |
| `pop()` | Removes and returns the element at the front of the queue. |
| `peek()` | Returns the element at the front without removing it. |
| `empty()` | Returns `true` if the queue is empty; otherwise, `false`. |

**Note:** You must use only standard stack operations.

## Examples

**Example 1:**

```text
Input:
["MyQueue", "push", "push", "peek", "pop", "empty"]
[[], [1], [2], [], [], []]

Output:
[null, null, null, 1, 1, false]

Explanation:
MyQueue myQueue = new MyQueue();
myQueue.push(1);
myQueue.push(2);
myQueue.peek();  // returns 1
myQueue.pop();   // returns 1
myQueue.empty(); // returns false
```

**Example 2:**

```text
Input:
["MyQueue", "push", "pop", "empty"]
[[], [5], [], []]

Output:
[null, null, 5, true]
```

## Approach: Two Stacks

The main challenge is implementing FIFO (First-In-First-Out) behavior using LIFO (Last-In-First-Out) stacks.

The solution uses two stacks:

- **Input Stack (`in_stack` / `s1`):** Stores newly inserted elements.
- **Output Stack (`out_stack` / `s2`):** Stores elements in the order required for queue operations.

### How It Works

**1. Push Operation**

Insert the new element into the input stack.

**2. Pop Operation**

- Check whether the output stack is empty.
- If it is empty, transfer all elements from the input stack to the output stack.
- Pop and return the top element of the output stack.

**3. Peek Operation**

- Check whether the output stack is empty.
- Transfer elements from the input stack if necessary.
- Return the top element without removing it.

**4. Empty Operation**

Return `true` only when both stacks are empty.

### Why Two Stacks Work

When elements are transferred from the input stack to the output stack, their order gets reversed.

This reversal makes the oldest inserted element available at the top of the output stack, providing FIFO behavior.

## Dry Run

Consider the following operations:

```text
push(1)
push(2)
push(3)
peek()
pop()
push(4)
pop()
```

| Operation | Input Stack | Output Stack | Result |
|---|---|---|---|
| push(1) | [1] | [] | — |
| push(2) | [1, 2] | [] | — |
| push(3) | [1, 2, 3] | [] | — |
| peek() | [] | [3, 2, 1] | 1 |
| pop() | [] | [3, 2] | 1 |
| push(4) | [4] | [3, 2] | — |
| pop() | [4] | [3] | 2 |

**Final Queue:** `[3, 4]`

The important observation is that new elements are not transferred while the output stack still contains elements. This preserves the correct queue order.

## Complexity Analysis

Let `n` represent the number of elements in the queue.

| Operation | Amortized Time Complexity | Explanation |
|---|---|---|
| `push(x)` | O(1) | Inserts an element into the input stack. |
| `pop()` | O(1) | Each element is transferred at most once. |
| `peek()` | O(1) | Reads the top of the output stack after any necessary transfer. |
| `empty()` | O(1) | Checks whether both stacks are empty. |

**Space Complexity:** O(n)

Both stacks together can store up to `n` elements.

**Important:** `pop()` and `peek()` can take O(n) time in an individual operation when elements need to be transferred. However, their amortized time complexity is O(1), because each element is transferred at most once.


## Key Learnings

- Understanding the difference between Stack (LIFO) and Queue (FIFO).
- Implementing a queue using two stacks.
- Reversing element order through stack operations.
- Understanding lazy element transfer.
- Applying amortized time complexity.
- Designing data structures using other data structures.

## Final Takeaway

A queue can be implemented efficiently using two stacks by reversing the element order only when necessary.

The input stack handles insertion, while the output stack handles removal and front-element access.

**Core Concept:** Two Stacks + Lazy Transfer = FIFO Queue with O(1) Amortized Operations.