# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.5-flash-lite`*

- **Time Complexity**: Formal Big-O with step-by-step breakdown.
  - Sorting the `people` array takes $O(n \log n)$, where $n$ is the number of people.
  - The `while` loop iterates through the array at most once, as the two pointers (`start` and `end`) move towards each other, taking $O(n)$ time.
  - Total Time Complexity: $O(n \log n) + O(n) = O(n \log n)$.

- **Space Complexity**: Formal Big-O (auxiliary memory vs return space).
  - The sorting algorithm used by Python (`Timsort`) requires $O(n)$ space in the worst case in Python versions prior to 3.11, or $O(\log n)$ to $O(n)$ auxiliary space depending on the Python implementation and sorting depth. 
  - The pointers and counter take $O(1)$ auxiliary space.
  - Auxiliary Space Complexity: $O(n)$ (due to Timsort workspace) or $O(1)$ if sorting in-place without considering the underlying stack frames of Python's Timsort.

- **Algorithmic Invariant**: Core technique (Two Pointers, DP, Monotonic Stack, etc.).
  - **Greedy Two Pointers**: By sorting the array in ascending order, we always attempt to pair the lightest available person (`people[start]`) with the heaviest available person (`people[end]`). If their combined weight exceeds the limit, the heaviest person must ride alone in their own boat because they cannot be paired with anyone lighter than `people[start]` either.

- **Edge Cases Handled**: Key boundaries verified by this logic.
  - **Single person**: The loop runs once, `start == end`, and correctly allocates 1 boat.
  - **People heavier than limit**: Handled correctly because the condition `people[start] + people[end] <= limit` fails, the heaviest person is processed alone (`end -= 1`), and `num_of_boats` increments.
  - **All people can share**: Pairs up every light and heavy person efficiently until `start > end`.

- **Optimization / Alternatives**: Possible micro-optimizations or alternate algorithmic approaches.
  - **Micro-optimizations**: In Python, local variable lookups are faster than global or attribute lookups, though the current implementation is already quite clean. 
  - **Alternatives**: Using a frequency array/bucket sort could reduce the time complexity to $O(n + \text{limit})$ if the `limit` is very small and constrained (e.g., `limit <= 30000`), but the sorting approach is much more general and preferred for arbitrary input ranges.
