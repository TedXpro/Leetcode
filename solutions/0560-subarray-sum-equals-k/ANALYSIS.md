# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

- **Time Complexity**: O(n). We iterate through the `nums` array exactly once. Inside the loop, hash map lookups (`in`) and insertions (`seen[total] = ...`) are O(1) on average. Thus, the total time complexity is linear relative to the number of elements in the input array.

- **Space Complexity**: O(n). In the worst case (where all prefix sums are unique), the hash map `seen` will store an entry for every element in the array, resulting in O(n) auxiliary space.

- **Algorithmic Invariant**: The core technique is the **Prefix Sum** method combined with a frequency map. The invariant is that at any index `i`, the hash map stores the frequency of all prefix sums `S[0...j]` (where `j < i`). By checking `total - k`, we identify how many previous indices `j` satisfy `S[i] - S[j] = k`, which is equivalent to the sum of the subarray `nums[j+1...i]` being `k`.

- **Edge Cases Handled**: 
    - **Empty Array**: The loop does not execute, returning 0.
    - **k = 0**: Handled correctly by the `seen = {0: 1}` initialization.
    - **Negative Numbers**: Prefix sums can decrease, but the logic remains valid as the hash map tracks all historical sums regardless of direction.
    - **Single Element**: Correctly checks if the element equals `k` or if `total - k` exists in the map.

- **Optimization / Alternatives**:
    - **Micro-optimizations**: Using `collections.defaultdict(int)` can slightly clean up the code, though it may be marginally slower than `dict.get()` due to object overhead.
    - **Alternatives**: A brute-force approach using nested loops would be O(n²), which is inefficient for large inputs. A sliding window approach is **not** applicable here because the array contains negative numbers, which prevents the window from having a monotonic property (i.e., expanding the window doesn't guarantee an increase in sum).
