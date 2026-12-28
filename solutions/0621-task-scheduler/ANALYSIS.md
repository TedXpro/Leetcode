# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

### Time Complexity
**$O(N)$**, where $N$ is the total number of tasks.
*   **Counting:** $O(N)$ to iterate through the input list and populate the hash map.
*   **Heap Operations:** The heap contains at most 26 unique tasks (constant $C=26$). Each cycle processes up to $n+1$ tasks. Since $n$ is also bounded by the number of tasks, and we perform heap operations on a constant-sized heap, each cycle takes $O(n \log C)$.
*   **Total:** The number of cycles is proportional to $N$. Thus, $O(N \cdot \log 26) \approx O(N)$.

### Space Complexity
**$O(1)$** (Auxiliary).
*   **Hash Map:** Stores at most 26 unique characters, which is $O(1)$.
*   **Heap:** Stores at most 26 integers, which is $O(1)$.
*   **Temp Storage:** Stores at most $n+1$ elements, but since $n$ is constrained by the alphabet size (max 26), this is also $O(1)$.
*   *Note:* The input list is $O(N)$, but auxiliary space remains constant regardless of input size.

### Algorithmic Invariant
**Greedy Strategy with Priority Queue.**
The algorithm maintains a "max-heap" to always prioritize the task with the highest remaining frequency. By processing tasks in chunks of $n+1$, it ensures that no two identical tasks are executed within the required cooling interval $n$.

### Edge Cases Handled
*   **$n = 0$:** The loop runs for `range(1)`, effectively processing tasks one by one without idle time.
*   **Single Task Type:** If only one task exists (e.g., `["A", "A", "A"]`, $n=2$), the logic correctly inserts idle time by exhausting the heap and relying on the `n+1` loop structure.
*   **Empty Input:** The `task_counts` dictionary remains empty, the heap is empty, and the function returns 0.
*   **Tasks with equal frequency:** The heap naturally handles ties by popping any of the max-frequency tasks.

### Optimization / Alternatives
*   **Mathematical Approach ($O(N)$ time, $O(1)$ space):** 
    The problem can be solved without a heap by calculating the number of "slots" created by the most frequent task.
    *   Formula: `(max_freq - 1) * (n + 1) + count_of_max_freq_tasks`.
    *   The result is `max(len(tasks), (max_freq - 1) * (n + 1) + count_of_max_freq_tasks)`.
    *   This is significantly faster as it avoids the overhead of heap operations and loop iterations.
*   **Micro-optimization:** In the provided code, `temp_storage` could be replaced by a simple list or deque, though given the constant size (max 26), the current implementation is already highly efficient.
