# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.5-flash-lite`*

- **Time Complexity**: Formal Big-O with step-by-step breakdown.
  - **O(n)** overall. The array `nums` is traversed once using the loop variable `i` (from `0` to `n - 1`). 
  - Each index is pushed onto the deque at most once and popped from the deque at most once. Therefore, the operations inside the `while` loop amortize to $O(1)$ per element over the entire execution of the algorithm.

- **Space Complexity**: Formal Big-O (auxiliary memory vs return space).
  - **O(k)** auxiliary space. The `deque` stores indices of elements within the current sliding window of size `k`. In the worst-case scenario (e.g., a strictly increasing array), the deque will store up to `k` elements.
  - The `answer` list takes $O(n - k + 1)$ space to store the results, which is considered the return value and typically excluded from auxiliary space complexity calculations.

- **Algorithmic Invariant**: Core technique (Two Pointers, DP, Monotonic Stack, etc.).
  - **Monotonic Decreasing Queue**: The deque stores indices of the array elements such that the values corresponding to these indices are in strictly decreasing order from left to right (`nums[deq[0]]` is always the maximum in the current window).
  - When a new element `nums[i]` is processed, all smaller elements from the right end of the deque are removed because they can never be the maximum window element as long as `nums[i]` is present and enters the window later.

- **Edge Cases Handled**: Key boundaries verified by this logic.
  - **$k = 1$**: Handled correctly; the window condition `i >= k - 1` triggers on every element, and the deque correctly contains single elements.
  - **Array sorted in ascending/descending order**: The monotonic queue efficiently purges useless elements, preventing the $O(n \cdot k)$ brute-force bottleneck.
  - **Window sliding past elements**: The check `deq[0] <= i - k` correctly evicts indices that have fallen out of the sliding window on the left.

- **Optimization / Alternatives**: Possible micro-optimizations or alternate algorithmic approaches.
  - **Heap / Priority Queue approach**: One could use a max-heap storing `(-nums[i], i)`, but this runs in $O(n \log n)$ time because lazy deletion is required to remove out-of-window elements.
  - **Segment Tree / Sparse Table**: These data structures can answer range maximum queries in $O(1)$ after $O(n \log n)$ or $O(n)$ preprocessing, but they are overkill compared to the optimal $O(n)$ Monotonic Queue approach.
  - **Micro-optimizations in Python**: Localizing `deque` methods (e.g., `deq.popleft`, `deq.append`) or avoiding method lookup overhead within the loop can marginally improve execution speed in tight Python loops, though the current implementation is already idiomatic and optimal.
