# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

- **Time Complexity**: O(k). The algorithm performs two linear passes: the first loop runs exactly `k` times to calculate the initial window sum, and the second loop runs `k` times to slide the window by subtracting the front element and adding the corresponding back element. Since $k \le n$, the complexity is linear relative to $k$.

- **Space Complexity**: O(1). The solution uses a constant amount of extra space for variables (`total`, `end`, `size`, `backPtr`, `answer`), regardless of the input size.

- **Algorithmic Invariant**: The core technique is a **Sliding Window**. By calculating the sum of the first $k$ cards and then iteratively replacing the rightmost card of the current window with the leftmost card from the end of the array, the algorithm maintains the sum of exactly $k$ cards chosen from the ends.

- **Edge Cases Handled**: 
    - `k == len(cardPoints)`: Handled by the `if k >= size` check, returning the sum of all cards.
    - `k == 1`: The logic correctly calculates the max of the first or last element.
    - `k == 0`: Though not explicitly constrained, the logic would return 0 (if initialized correctly) or handle the empty case.

- **Optimization / Alternatives**: 
    - **Sliding Window on Complement**: A more idiomatic approach is to calculate the sum of the entire array and subtract the sum of a sliding window of size `(n - k)`. This finds the minimum sum of the "middle" cards, which is mathematically equivalent to maximizing the sum of the "end" cards.
    - **Readability**: The current implementation uses a `while` loop with manual pointer management; using a `for` loop with `range` would be more Pythonic and less error-prone.
