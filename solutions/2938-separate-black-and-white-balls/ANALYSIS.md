# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.5-flash-lite`*

- **Time Complexity**: Formal Big-O with step-by-step breakdown.
  - **$O(n)$**: The algorithm uses a single `for` loop that iterates through the string `s` of length $n$ exactly once.
  - Inside the loop, constant-time operations are performed: checking character equality (`ch == '0'`), integer addition (`minimum_swaps += ones` or `ones += 1`), which take $O(1)$ time per character.
  - Overall time complexity is $O(n)$.

- **Space Complexity**: Formal Big-O (auxiliary memory vs return space).
  - **$O(1)$**: The solution only uses two integer variables (`ones` and `minimum_swaps`) to maintain the state. No additional data structures (like arrays, lists, or recursion stacks) scale with the input size $n$.
  - Auxiliary space is constant, so space complexity is $O(1)$.

- **Algorithmic Invariant**: Core technique (Two Pointers, DP, Monotonic Stack, etc.).
  - **Greedy Counting / Prefix Accumulation**: As we traverse from left to right, any '0' encountered must swap past all previously seen '1's to reach its desired relative position on the left side. The invariant maintained is that `ones` always accurately tracks the count of '1's encountered to the left of the current index. Each time a '0' is found, adding the current `ones` count correctly calculates the minimum number of adjacent swaps required for that specific '0'.

- **Edge Cases Handled**: Key boundaries verified by this logic.
  - **All '1's (`"1111"`)**: `ch` is never `'0'`, `ones` increments up to $n$, and `minimum_swaps` remains `0`.
  - **All '0's (`"0000"`)**: `ones` remains `0`, `minimum_swaps` remains `0` because no '1's exist to block the '0's.
  - **Already sorted (`"0011"`)**: The '0's appear when `ones` is `0`, adding `0` to `minimum_swaps`; the subsequent '1's increment `ones`. Total swaps = `0`.
  - **Reverse sorted (`"1100"`)**: Each '0' encounters accumulated `ones` (which equals $2$), resulting in $2 + 2 = 4$ total swaps.

- **Optimization / Alternatives**: Possible micro-optimizations or alternate algorithmic approaches.
  - **Two Pointers Approach**: Instead of traversing and adding continuously, one could use a two-pointer approach (one pointer scanning for '0's from the left or right and another tracking '1's), but it would still require $O(n)$ time and offer no asymptotic improvement.
  - **Micro-optimizations**: In Python, the current implementation is already optimal in terms of Pythonic idioms, utilizing a direct loop over the string iterator without index lookups.
