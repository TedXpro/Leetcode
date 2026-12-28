# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

### Time Complexity
**$O(N \log N)$**
*   **Sorting**: The `intervals.sort()` call takes $O(N \log N)$, where $N$ is the number of intervals.
*   **Traversal**: The nested `while` loops visit each interval at most once. The outer loop increments `index` to `i`, and the inner loop increments `i`. Each interval is processed a constant number of times, resulting in $O(N)$ for the traversal phase.
*   **Total**: $O(N \log N + N) = O(N \log N)$.

### Space Complexity
**$O(1)$** (Auxiliary)
*   The algorithm sorts the input list in-place (depending on Python's Timsort implementation, which may use $O(N)$ stack space, but strictly speaking, the algorithm uses $O(1)$ additional space for variables `index`, `size`, `answer`, `start`, `end`, and `i`).
*   No additional data structures proportional to input size are created.

### Algorithmic Invariant
**Greedy Strategy (Interval Scheduling)**
*   The core technique is a **Greedy approach** combined with **Two Pointers**. By sorting by start times, the algorithm attempts to identify overlapping clusters. When an overlap is detected (`intervals[i][0] < end`), it greedily removes the interval that extends further, effectively keeping the interval with the smaller `end` time to minimize future conflicts.

### Edge Cases Handled
*   **Empty Input**: If `intervals` is `[]`, `size` is 0, the `while` loop is skipped, and it returns `0`.
*   **Single Interval**: If `size` is 1, the inner loop condition `i < size` fails immediately, returning `0`.
*   **Fully Contained Intervals**: The logic `if intervals[i][1] < end: break` correctly handles cases where a new interval is entirely inside the current one, ensuring the "shorter" interval is kept.
*   **Non-overlapping Intervals**: The `else: break` correctly advances the `index` to the next non-overlapping interval.

### Optimization / Alternatives
*   **Standard Greedy Approach**: The provided solution is slightly unconventional in its nested loop structure. A more standard, cleaner greedy approach involves sorting by **end times**. By keeping track of the `end` of the last added interval, you can iterate through the list once: if the next interval's `start` is less than the current `end`, increment the count (remove); otherwise, update the `end`.
*   **Micro-optimization**: The current implementation uses nested `while` loops which can be simplified into a single `for` loop, reducing code complexity and potential overhead.
*   **Space Trade-off**: If the input list cannot be modified, one would need $O(N)$ space to create a copy before sorting.
