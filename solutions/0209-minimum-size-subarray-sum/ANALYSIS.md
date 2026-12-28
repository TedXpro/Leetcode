# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

### Time Complexity
**$O(n)$**
*   **Breakdown**: Although there are nested `while` loops, the `end` pointer traverses the array exactly once ($0$ to $n$), and the `start` pointer also traverses the array at most once ($0$ to $n$). Each element is added to `curr_sum` once and subtracted from `curr_sum` once. Thus, the total number of operations is $2n$, resulting in linear time complexity.

### Space Complexity
**$O(1)$**
*   **Auxiliary Memory**: The algorithm uses a constant amount of extra space for variables (`min_subarray`, `start`, `end`, `curr_sum`), regardless of the input size.
*   **Return Space**: The return value is a single integer, which does not scale with input size.

### Algorithmic Invariant
**Sliding Window (Two Pointers)**
*   The algorithm maintains a dynamic window `[start, end)` such that `curr_sum` is the sum of elements within that window. It expands the `end` pointer to satisfy the condition (`curr_sum >= target`) and contracts the `start` pointer to minimize the window size while maintaining the condition.

### Edge Cases Handled
*   **No valid subarray**: If the sum of all elements is less than `target`, `min_subarray` remains `float('inf')`, and the function correctly returns `0`.
*   **Single element satisfying target**: The logic handles cases where `nums[i] >= target` by immediately shrinking the window to size 1.
*   **Empty array**: The `while` loop condition `start < len(nums)` prevents execution on empty inputs, returning `0`.
*   **Exact match**: If a subarray sum equals `target`, the logic correctly updates `min_subarray`.

### Optimization / Alternatives
*   **Micro-optimization**: The `start < len(nums)` check in the inner `while` loop is technically redundant because `start` will never exceed `end`, and `end` is bounded by `len(nums)`. Removing it slightly cleans up the logic.
*   **Alternative (Binary Search)**: One could precompute a **Prefix Sum** array and use binary search for each index to find the smallest valid window. This would result in **$O(n \log n)$** time complexity, which is less efficient but useful if the array were static and multiple queries were performed.
*   **Alternative (Deque)**: Not applicable here as the array contains positive integers; however, if the array contained negative numbers, this sliding window approach would fail, requiring a different strategy (e.g., a monotonic queue or prefix sum hash map).
