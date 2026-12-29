# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

- **Time Complexity**: O(m * n). The algorithm performs a single BFS traversal where each cell is added to the queue at most once. The initial scan to find rotten oranges takes O(m * n), and the final scan to check for remaining fresh oranges also takes O(m * n). Since each cell is processed a constant number of times, the total time complexity is linear relative to the number of cells.

- **Space Complexity**: O(m * n). The auxiliary space is dominated by the `deque`, which in the worst case (e.g., a grid filled with rotten oranges) stores O(m * n) coordinates. The grid itself is modified in-place, so no additional space is required for the input structure.

- **Algorithmic Invariant**: Multi-source Breadth-First Search. By initializing the queue with all rotten oranges simultaneously, the BFS naturally processes the grid in "layers" of time, ensuring that the shortest path (minimum minutes) to rot every reachable fresh orange is found.

- **Edge Cases Handled**: 
    - Empty grid: Handled by the initial loops (though constraints usually imply at least 1x1).
    - No fresh oranges: The `minutes` counter remains 0, and the final check returns 0 correctly.
    - No rotten oranges: The queue remains empty, and the final check returns -1 if fresh oranges exist.
    - Disconnected components: If fresh oranges are unreachable, the final scan detects them and returns -1.

- **Optimization / Alternatives**: 
    - **Directional Arrays**: Instead of four `if` statements, use a list of tuples `[(0, 1), (0, -1), (1, 0), (-1, 0)]` and iterate through them to reduce code duplication.
    - **Fresh Count**: Instead of a final O(m * n) scan, maintain a `fresh_count` variable during the initial scan and decrement it whenever a fresh orange is turned rotten. If `fresh_count` is 0 at the end, return `minutes`.
    - **Memory**: If the grid is extremely large and sparse, a coordinate-based approach using a set might be more memory-efficient, though BFS on the grid is generally optimal for this problem.
