# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.5-flash-lite`*

- **Time Complexity**: Formal Big-O with step-by-step breakdown.
  - Let $N$ be the number of strings in the input list `strs` and $K$ be the maximum length of a string.
  - Iterating through the list `strs` takes $O(N)$ time.
  - For each string, sorting its characters takes $O(K \log K)$ time.
  - Joining the sorted characters into a string takes $O(K)$ time.
  - Dictionary lookups and insertions take $O(K)$ time on average (due to hashing the string of length $K$).
  - Therefore, the total time complexity is $O(N \cdot K \log K)$.

- **Space Complexity**: Formal Big-O (auxiliary memory vs return space).
  - The auxiliary space is dominated by `anagram_dict`, which stores every string from the input. In the worst-case scenario (where no anagrams exist), the dictionary stores $N$ keys of length $K$ and $N$ values containing the original strings.
  - Auxiliary Space: $O(N \cdot K)$ to store the hash map.
  - Return Space: $O(N \cdot K)$ to store the final grouped output list.

- **Algorithmic Invariant**: Core technique (Two Pointers, DP, Monotonic Stack, etc.).
  - **Canonical Representation / Hash Map Grouping**: Anagrams share the exact same character frequency profile. By sorting the characters of each string, we create a deterministic "canonical" key for that group. All anagrams will map to this identical key, allowing the hash map to group them together under `setdefault`.

- **Edge Cases Handled**: Key boundaries verified by this logic.
  - **Empty list (`[]`)**: The loop doesn't execute, `anagram_dict` remains empty, and the function correctly returns an empty list `[]`.
  - **List with a single string (`["a"]`)**: Handled correctly; creates one entry in the dictionary and returns `[["a"]]`.
  - **List with empty strings (`[""]`)**: An empty string sorts to an empty string `""`, which correctly groups all empty strings together.
  - **Duplicate strings (`["eat", "eat"]`)**: Correctly grouped into the same list since their sorted keys and values are identical.

- **Optimization / Alternatives**: Possible micro-optimizations or alternate algorithmic approaches.
  - **Character Count Tuple (Alternative)**: Instead of sorting each string in $O(K \log K)$, we can count the frequency of each character (e.g., using an array of size 26) and convert it to a tuple of counts to use as the dictionary key. This reduces the time complexity to $O(N \cdot K)$, which is faster when $K$ is large.
  - **Pythonic Refactoring**: The second loop to build the `answer` list can be simplified into a single return statement: `return list(anagram_dict.values())`.
