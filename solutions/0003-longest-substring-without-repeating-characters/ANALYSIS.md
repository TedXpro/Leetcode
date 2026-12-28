# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.1-flash-lite`*

### Time Complexity
**$O(N^2)$**
*   **Breakdown:** The algorithm uses a nested structure. The `while` loop advances the `start` pointer, and the `for` loop scans forward from `start`. In the worst case (e.g., a string with no repeating characters or a string where the repeat is always at the end), the inner loop traverses a significant portion of the remaining string for each `start` position. Because the `memo_location` dictionary is cleared and the `start` pointer only increments by one or jumps to a new position, the nested iteration results in quadratic behavior.

### Space Complexity
**$O(\min(N, M))$**
*   **Auxiliary Memory:** $O(M)$, where $M$ is the size of the character set (alphabet). The `memo_location` dictionary stores at most $M$ unique characters.
*   **Return Space:** $O(1)$, as the function returns a single integer.

### Algorithmic Invariant
**Two Pointers (Sliding Window)**
*   The algorithm maintains a "window" defined by `start` and `curr`. It attempts to expand the window until a duplicate character is found, at which point it "slides" the `start` pointer to the position immediately after the first occurrence of the duplicate character.

### Edge Cases Handled
*   **Empty String:** The code implicitly returns `0` (the `while` loop condition `start < len(s)` fails immediately, and the final return evaluates `0 >= 0`).
*   **Single Character:** Handled by the explicit `if len(s) == 1` check.
*   **All Unique Characters:** The `for` loop completes without hitting the `break`, and the final `return` statement correctly calculates the length using the remaining `memo_location` size.
*   **String with All Same Characters:** The `break` triggers immediately, correctly resetting the window.

### Optimization / Alternatives
*   **Sliding Window (Optimized):** The current solution is $O(N^2)$ because it clears the dictionary and restarts the scan. This can be optimized to **$O(N)$** by using a single pass with a dictionary that stores the *last seen index* of each character. Instead of clearing the dictionary, you simply update the `start` pointer to `max(start, memo_location[s[curr]] + 1)`.
*   **Space Optimization:** If the character set is limited (e.g., ASCII), an integer array of size 128 or 256 can replace the dictionary for faster lookups and lower constant-time overhead.
