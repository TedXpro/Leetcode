# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

- **Time Complexity**: O(n). Although there is a nested `while` loop, each index is pushed onto the stack exactly once and popped at most once. Therefore, the total number of operations is proportional to 2n, simplifying to O(n).

- **Space Complexity**: O(n). The auxiliary space is O(n) for the stack in the worst case (e.g., a strictly decreasing temperature list). The `answer` array is the required output space and is not typically counted as auxiliary space.

- **Algorithmic Invariant**: Monotonic Stack. The stack maintains a sequence of temperatures in non-increasing order. When a temperature higher than the stack top is encountered, the invariant is restored by popping elements, effectively finding the "next greater element" for those indices.

- **Edge Cases Handled**: 
    - Empty input: Handled by `range(0)`, returning an empty list.
    - Single element: Loop runs once, stack remains, `answer` stays `[0]`.
    - Strictly decreasing temperatures: No pops occur, `answer` remains all zeros.
    - Strictly increasing temperatures: Every element is popped immediately, correctly calculating a distance of 1 for all.

- **Optimization / Alternatives**: 
    - **Micro-optimization**: Instead of storing tuples `(temperature, index)`, you can store only the `index` in the stack and access `temperatures[stack[-1]]` to save memory.
    - **Alternative**: A backward pass approach can solve this in O(n) time and O(1) auxiliary space (excluding the output array) by using the already computed `answer` values to "jump" to the next potential warmer day, avoiding the need for a stack.
