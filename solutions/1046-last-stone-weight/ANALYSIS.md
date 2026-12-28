# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.5-flash-lite`*

- **Time Complexity**: $O(N \log N)$
  - Converting the list into a max-heap using `heapify` takes $O(N)$ time.
  - In the worst case, we perform up to $N$ iterations. In each iteration, we pop twice and potentially push once, taking $O(\log N)$ time per heap operation.
  - Total time: $O(N) + O(N \log N) = O(N \log N)$.

- **Space Complexity**: $O(N)$ auxiliary space (excluding the output value).
  - Python's `heapq` module implements min-heaps, so we negate the stone weights to simulate a max-heap, storing them in a new list of size $N$. 
  - No additional data structures are used beyond the input representation.

- **Algorithmic Invariant**: **Greedy Heap / Priority Queue**
  - At every step, always extract the two largest elements from the collection, compute their difference, and push the remainder back until 0 or 1 elements remain.

- **Edge Cases Handled**:
  - **Empty stone list**: Handled by the ternary `if heap else 0`, returning `0`.
  - **Single stone**: The `while len(heap) > 1` loop is skipped, and it directly returns that single stone’s weight.
  - **All stones destroyed (even number with equal weights)**: The final check `if heap else 0` safely returns `0` when the heap is empty.

- **Optimization / Alternatives**:
  - **Bucket Sort / Counting Sort**: Since stone weights are typically small bounded integers (e.g., LeetCode constraints usually restrict stone weights to $\le 1000$), an array/frequency map can achieve $O(N + K)$ time complexity where $K$ is the maximum stone weight.
  - **Micro-optimization**: In Python, utilizing `heapq.heappushpop()` or `heapq.heapreplace()` can reduce overhead when pushing and popping repeatedly, though the current implementation is already optimal for general inputs.
