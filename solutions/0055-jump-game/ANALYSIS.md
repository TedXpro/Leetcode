# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

- **Time Complexity**: O(n), where n is the length of the input list. The algorithm performs a single linear pass through the array, executing constant-time operations (comparison, addition, and `max`) for each element.
- **Space Complexity**: O(1). The algorithm uses only a single integer variable (`farthest`) to track state, regardless of the input size.
- **Algorithmic Invariant**: The variable `farthest` maintains the maximum index reachable from all indices visited so far. If the current index `i` exceeds `farthest`, it implies a "gap" exists that cannot be bridged, making the target unreachable.
- **Edge Cases Handled**: 
    - Single-element arrays (`[0]`): The loop runs once, `i` is 0, `farthest` is 0, returns `True`.
    - Arrays with zeros: The `i > farthest` check correctly identifies if a zero blocks progress.
    - Large jumps: The `max` function ensures that even if a small jump is encountered, the previous long-range jump is preserved.
- **Optimization / Alternatives**: 
    - **Greedy Backward**: One could iterate from `len(nums) - 2` down to `0`, updating a `goal` pointer whenever `i + nums[i] >= goal`. This is equally efficient but conceptually different.
    - **Dynamic Programming**: A bottom-up DP approach (O(n²)) is possible but inefficient due to redundant subproblem calculations, making this greedy approach the optimal solution.
