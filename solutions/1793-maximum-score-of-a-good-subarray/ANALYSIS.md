# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.5-flash-lite`*

- **Time Complexity**: Formal Big-O with step-by-step breakdown.
  - **O(n)** time complexity. 
  - Appending a `0` to `nums` takes $O(1)$ and increases the array length to $n+1$.
  - The `for` loop iterates $n+1$ times, once for each element.
  - Each element is pushed onto the stack exactly once and popped from the stack at most once. Therefore, the inner `while` loop runs at most $n+1$ times across the entire execution of the algorithm.
  - All stack operations (`append`, `pop`, accessing `stack[-1]`) take $O(1)$ time.
  - Total time: $O(n) + O(n) = O(n)$.

- **Space Complexity**: Formal Big-O (auxiliary memory vs return space).
  - **O(n)** auxiliary space complexity.
  - The `stack` stores indices of the `nums` array. In the worst-case scenario (e.g., a strictly increasing array), the stack will grow to store all $n+1$ indices.
  - Modifying `nums` in place by appending `0` requires $O(1)$ space.
  - The return value (`max_score`) requires $O(1)$ space.
  - Total auxiliary space: $O(n)$.

- **Algorithmic Invariant**: Core technique (Two Pointers, DP, Monotonic Stack, etc.).
  - The core technique is a **Monotonic Increasing Stack**, traditionally used to find the maximum rectangular area in a histogram (like LeetCode 84). 
  - The invariant maintained by the stack is that the indices stored in the stack always point to values in `nums` that are strictly increasing from bottom to top. 
  - When a smaller element is encountered at index `i`, it acts as a "boundary" that terminates the potential expansion of all larger bars currently on top of the stack, allowing us to evaluate the maximum possible score for subarrays where those popped bars act as the minimum element.

- **Edge Cases Handled**: Index boundaries and position constraints.
  - **$k$ is at the edges ($k=0$ or $k=n-1$)**: Handled correctly because the bounding conditions `left <= k` and `k <= right` accurately reflect whether the current subarray encompasses the mandatory index $k$.
  - **Strictly increasing or decreasing arrays**: Handled by appending `0` at the end, which forces all remaining elements in the stack to be popped and evaluated at the end of the iteration.
  - **Duplicate elements**: The strict inequality `nums[i] < nums[stack[-1]]` ensures that equal elements are safely grouped without prematurely triggering pops, correctly capturing the widest possible valid range for duplicate values.

- **Optimization / Alternatives**: Possible micro-optimizations or alternate algorithmic approaches.
  - **Two Pointers Approach ($O(n)$ time, $O(1)$ space)**: Instead of a monotonic stack, we can expand outwards from index $k$ using two pointers (`left` and `right`). At each step, we greedily move the pointer (either left or right) that points to the larger value to maximize the minimum height of the resulting window. This achieves the same $O(n)$ time complexity while reducing auxiliary space complexity to $O(1)$.
