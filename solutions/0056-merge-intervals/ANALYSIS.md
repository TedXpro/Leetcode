# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

### Time Complexity
**$O(n \log n)$**
1.  **Sorting**: `intervals.sort()` takes $O(n \log n)$, where $n$ is the number of intervals.
2.  **Merging**: The nested `while` loops visit each interval exactly once. The outer loop advances `index` to `i`, and the inner loop increments `i`. Thus, the merging process is $O(n)$.
3.  **Total**: $O(n \log n + n) = O(n \log n)$.

### Space Complexity
**$O(n)$**
*   **Auxiliary Space**: $O(n)$ or $O(\log n)$ depending on the Python implementation of Timsort (which requires $O(n)$ in the worst case for temporary storage).
*   **Return Space**: $O(n)$ to store the merged intervals in the `answer` list.

### Algorithmic Invariant
**Sorting + Greedy Two-Pointer (Look-ahead)**
The algorithm relies on the invariant that after sorting by start times, any overlapping intervals must be contiguous. It uses a greedy approach to extend the `end` boundary as far as possible for a given `start` before finalizing the interval.

### Edge Cases Handled
*   **Empty Input**: `size = 0` results in the `while` loop being skipped, returning an empty list.
*   **Single Interval**: The inner loop runs once, and the interval is appended immediately.
*   **Fully Contained Intervals**: `max(end, intervals[i][1])` correctly handles cases like `[1, 5]` and `[2, 3]`, keeping the original `end`.
*   **Disjoint Intervals**: The `else: break` correctly terminates the inner loop when the next interval starts after the current `end`.
*   **Identical Intervals**: Handled correctly by the `<=` condition.

### Optimization / Alternatives
*   **Micro-optimization**: The current implementation uses a nested `while` loop with manual index management. This can be simplified into a single pass using a `for` loop, which is more idiomatic in Python:
    ```python
    intervals.sort()
    merged = [intervals[0]]
    for current in intervals[1:]:
        if current[0] <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], current[1])
        else:
            merged.append(current)
    ```
*   **Alternative**: If the intervals were already sorted or had a constrained range, a **Sweep Line** algorithm or a **Difference Array** could be used, though these are generally overkill for this specific problem.
