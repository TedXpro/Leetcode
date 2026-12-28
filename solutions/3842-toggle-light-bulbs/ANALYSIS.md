# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

### Time Complexity
**$O(N \log N)$**
1. **Iteration**: The loop traverses the input list `bulbs` once, performing $O(1)$ average-time set operations (add/remove) for each of the $N$ elements. This takes $O(N)$.
2. **Sorting**: Converting the set to a list and sorting it takes $O(K \log K)$, where $K$ is the number of unique bulbs remaining in the set ($K \le N$).
3. **Total**: $O(N + K \log K)$, which simplifies to **$O(N \log N)$** in the worst case.

### Space Complexity
**$O(N)$**
* **Auxiliary Space**: $O(N)$ to store the `currently_on` set in the worst case (where every bulb appears an odd number of times).
* **Return Space**: $O(N)$ to store the resulting sorted list.

### Algorithmic Invariant
**Hash Set Toggle (XOR-equivalent logic)**
The algorithm maintains the state of each bulb using a hash set. The invariant is that the set contains exactly those bulbs that have been toggled an odd number of times. The `if-else` logic acts as a logical XOR gate: `state = state ^ 1`.

### Edge Cases Handled
* **Empty Input**: Returns an empty list `[]`.
* **Even Occurrences**: Bulbs toggled an even number of times are correctly removed from the set.
* **Single Occurrence**: Bulbs toggled once remain in the set.
* **Unsorted Input**: The final `sorted()` call ensures the output meets standard requirements for deterministic ordering.

### Optimization / Alternatives
* **Bit Manipulation (If constraints allow)**: If the bulb IDs are within a small, known range $[0, M]$, a boolean array or bitmask could replace the hash set to reduce overhead.
* **Frequency Counting**: If the input is extremely large and contains many duplicates, using `collections.Counter` followed by a list comprehension `[b for b, count in counter.items() if count % 2 != 0]` and then sorting would be functionally equivalent but potentially faster due to optimized C-implementations in Python.
* **Sorting Avoidance**: If the problem does not require the output to be sorted, removing the `sorted()` call reduces the complexity to **$O(N)$**.
