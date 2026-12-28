# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.5-flash-lite`*

- **Time Complexity**: Formal Big-O with step-by-step breakdown.
  - The algorithm iterates through the `prices` list of length $n$ exactly once using a single `for` loop: $\mathcal{O}(n)$.
  - Inside the loop, constant-time operations are performed: comparisons (`if price < curr_smallest`), variable assignments, and the `max()` function evaluation: $\mathcal{O}(1)$.
  - Total Time Complexity: $\mathcal{O}(n) \times \mathcal{O}(1) = \mathcal{O}(n)$.

- **Space Complexity**: Formal Big-O (auxiliary memory vs return space).
  - The algorithm only uses two scalar tracking variables (`max_profit` and `curr_smallest`), which take a constant amount of extra memory regardless of the input size.
  - The return value is a single integer, which does not count toward auxiliary space.
  - Total Auxiliary Space Complexity: $\mathcal{O}(1)$.

- **Algorithmic Invariant**: Core technique (Two Pointers, DP, Monotonic Stack, etc.).
  - **Greedy / One-Pass Min-Tracking**: As the algorithm iterates forward, `curr_smallest` always maintains the minimum price seen so far in the prefix of the array `prices[0...i]`. Simultaneously, `max_profit` greedily tracks the maximum difference between the current price and this historical minimum. This ensures that we implicitly consider buying at the absolute lowest past price for every potential selling day.

- **Edge Cases Handled**: Key boundaries verified by this logic.
  - **Single Element / Two Elements (`len(prices) <= 2`)**: Handled correctly. If `len(prices) == 1`, the loop runs once, `curr_smallest` equals `prices[0]`, the `else` block evaluates `max(0, prices[0] - prices[0])`, returning `0`.
  - **Strictly Decreasing Prices**: If the stock price drops every day (e.g., `[5, 4, 3, 2, 1]`), `price < curr_smallest` is always true, `curr_smallest` continually updates downward, and `max_profit` remains `0`.
  - **Already Sorted / Optimal at the End**: The algorithm correctly computes profit for the absolute global minimum and maximum, even if the minimum appears early and the maximum appears late.

- **Optimization / Alternatives**: Possible micro-optimizations or alternate algorithmic approaches.
  - **Micro-optimizations**: In Python, replacing the built-in `max(max_profit, price - curr_smallest)` with an explicit conditional (`if price - curr_smallest > max_profit: max_profit = price - curr_smallest`) can slightly reduce function call overhead, though the current code is already highly idiomatic and performant.
  - **Brute Force (Alternative)**: Checking all pairs of buy and sell days using nested loops would yield an $\mathcal{O}(n^2)$ time complexity, which is suboptimal and would TLE on LeetCode.
  - **Kadane's Algorithm (Alternative)**: This problem can be mathematically transformed into the Maximum Subarray problem by taking daily price differences ($\text{prices}[i] - \text{prices}[i-1]$) and finding the maximum subarray sum. However, that approach runs in $\mathcal{O}(n)$ time and $\mathcal{O}(n)$ space (or $\mathcal{O}(1)$ if modified), making the current min-tracking approach cleaner and more direct.
