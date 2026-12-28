# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.5-flash-lite`*

- **Time Complexity**: $O(N \log k)$
  - Counting frequencies takes $O(N)$ time, where $N$ is the number of elements in `nums`.
  - Iterating through the frequency map takes $O(U)$ time, where $U$ is the number of unique elements ($U \le N$).
  - For each unique element, pushing to and potentially popping from a heap of size at most $k$ takes $O(\log k)$ time. Thus, the heap operations take $O(U \log k)$ time.
  - Overall: $O(N + U \log k)$, which simplifies to $O(N \log k)$ since $U \le N$.

- **Space Complexity**: $O(N)$ auxiliary memory (excluding return space).
  - The frequency dictionary (`freq_holder`) stores up to $U$ unique elements, taking $O(U)$ space.
  - The min-heap stores at most $k + 1$ elements, taking $O(k)$ space.
  - Overall auxiliary space is $O(U + k)$, which is $O(N)$ in the worst case (all elements unique). The final return list requires $O(k)$ space.

- **Algorithmic Invariant**: Min-Heap with Bounded Size.
  - The heap always maintains the $k$ elements with the highest frequencies seen so far. By keeping the heap size capped at $k$ (popping the minimum frequency element whenever size exceeds $k$), the bottom of the heap always drops the lowest frequency, leaving the top $k$ frequent elements at the end.

- **Edge Cases Handled**:
  - $k$ equals the number of unique elements in `nums` (handled correctly as the heap will grow to size $k$ without dropping any).
  - Arrays with a single element (the loop runs once, heap size stays 1, returns the single element).
  - Negative numbers and zero values in `nums` (handled natively by Python dictionaries and tuples).
  - All elements having the same frequency (handled correctly; the heap keeps any valid subset of size $k$).

- **Optimization / Alternatives**:
  - *Micro-optimization*: Use `heapq.nlargest(k, freq_holder.keys(), key=freq_holder.get)` which accomplishes the same heap logic in a highly optimized, single-line C-backed implementation.
  - *Alternative (Bucket Sort)*: Achieve $O(N)$ time complexity by creating frequency buckets (an array of lists where the index represents the frequency), avoiding the $\log k$ sorting overhead of heaps.
