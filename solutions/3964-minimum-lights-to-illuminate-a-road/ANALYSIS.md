# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

### Time Complexity: $O(N \log N)$
*   **Preprocessing**: Iterating through the `lights` array to build `light_coverage` takes $O(N)$.
*   **Sorting**: Sorting the `light_coverage` list takes $O(K \log K)$, where $K$ is the number of lights ($K \le N$).
*   **Merging**: The nested `while` loop iterates through each light exactly once, resulting in $O(K)$.
*   **Final Calculation**: The final loop iterates through the merged intervals, taking $O(K)$.
*   **Total**: $O(N + K \log K)$, which simplifies to **$O(N \log N)$** in the worst case.

### Space Complexity: $O(N)$
*   **Auxiliary Memory**: $O(N)$ to store the `light_coverage` list and the `overlapping_lights` list.
*   **Return Space**: $O(1)$ (the result is a single integer).
*   **Total**: **$O(N)$**.

### Algorithmic Invariant
*   **Greedy Interval Merging**: The solution uses a **Greedy approach** combined with **Interval Merging**. It treats the road as a series of segments, identifies the union of all illuminated ranges, and calculates the gaps between these ranges to determine the minimum number of lights needed to cover the remaining unlit segments.

### Edge Cases Handled
*   **No Lights**: If `lights` contains only zeros, the `overlapping_lights` list remains empty, and the final calculation correctly treats the entire road as a gap.
*   **Full Coverage**: If the merged intervals cover the entire range $[0, size-1]$, the `gap` calculations result in zero, correctly returning 0.
*   **Single Light**: Handled by the `min/max` bounds logic ensuring indices stay within $[0, size-1]$.
*   **Disjoint Intervals**: The logic correctly identifies gaps between non-contiguous light ranges.

### Optimization / Alternatives
*   **Greedy Jump (Optimal Approach)**: The current solution is $O(N \log N)$ due to sorting. A more efficient $O(N)$ approach exists:
    *   Start at index `i = 0`.
    *   At each step, look for the rightmost light that can cover the current unlit index `i` (i.e., a light at `j` where `j - lights[j] <= i`).
    *   Pick the light that covers the furthest point to the right (`j + lights[j]`).
    *   Update `i` to `furthest_reach + 1` and repeat.
*   **Micro-optimization**: The current code uses `(gap + 2) // 3` to calculate lights needed for a gap. This assumes a fixed coverage radius of 1 (or a specific problem constraint). If the problem allows variable radii, the $O(N)$ greedy jump is strictly superior as it avoids interval merging entirely.
