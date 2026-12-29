# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

- **Time Complexity**: O(M * N), where M is the number of rows and N is the number of columns. Each cell in the grid is visited exactly once by the nested loops and at most once by the recursive `spread_and_check` function. The constant number of recursive calls (4 directions) per cell ensures linear time relative to the total number of grid elements.

- **Space Complexity**: O(M * N). The auxiliary space is dominated by the `self.seen` set, which stores up to M * N coordinates in the worst case (an island covering the entire grid). Additionally, the recursion stack can reach a depth of O(M * N) in the worst case (e.g., a grid filled entirely with '1's).

- **Algorithmic Invariant**: The algorithm maintains the invariant that every cell marked as '1' is either part of an island already counted or will be visited and added to the `seen` set during the traversal initiated by the first encounter of that island.

- **Edge Cases Handled**: 
    - Empty grid (though constraints usually imply M, N >= 1).
    - Grid with no islands (all '0's).
    - Grid with a single island covering the entire area.
    - Grid with multiple disconnected islands.
    - Boundaries (row/col indices < 0 or >= dimensions) are explicitly checked in the recursive base case.

- **Optimization / Alternatives**: 
    - **In-place modification**: Instead of using a `self.seen` set, you can mutate the input `grid` by changing '1's to '0's (or another character) as they are visited. This reduces auxiliary space complexity to O(min(M, N)) for the recursion stack.
    - **Breadth-First Search (BFS)**: Using a queue instead of recursion avoids potential `RecursionError` (stack overflow) on very large grids.
    - **Union-Find (Disjoint Set Union)**: An alternative approach that iterates through the grid and unions adjacent '1's, counting the number of connected components.
