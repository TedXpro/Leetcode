# Complexity & Algorithmic Analysis


## Python3 Analysis

> *Reviewed with `gemini-3.5-flash-lite`*

- **Time Complexity**: $O(n)$
  - We iterate through the list of numbers `nums` of size $n$ exactly once.
  - In each iteration, the algorithm performs a dictionary lookup (`curr in temp`) and a dictionary insertion (`temp[nums[i]] = i`). 
  - Hash map lookups and insertions operate in $O(1)$ average time.
  - Therefore, the total time complexity is $O(n) \times O(1) = O(n)$.

- **Space Complexity**: $O(n)$
  - The auxiliary space is dominated by the hash map `temp`.
  - In the worst-case scenario (e.g., the target pair is at the very end of the array, or no pair exists), the algorithm stores every element of `nums` along with its index in the hash map.
  - Thus, the auxiliary space complexity is $O(n)$. The returned list `[i, temp[curr]]` takes $O(1)$ space.

- **Algorithmic Invariant**: Hash Map Complement Lookup
  - As we iterate through the array, for every element `nums[i]`, we check whether its required complement (`target - nums[i]`) has already been stored in the hash map from a previous iteration. If it exists, we have found our two indices; if not, we record the current element and its index for future lookups.

- **Edge Cases Handled**:
  - **Two elements**: Correctly finds the solution if it exists in the first two elements.
  - **Negative numbers**: Successfully handles negative integers and calculations involving zero because subtraction (`target - nums[i]`) works uniformly across the integer domain.
  - **No solution / Empty array**: The function safely returns an empty list `[]` if the loop terminates without finding a matching complement (though standard LeetCode constraints guarantee at least one valid solution).

- **Optimization / Alternatives**:
  - **Brute Force ($O(n^2)$ time, $O(1)$ space)**: Using nested loops to check every possible pair. This avoids extra space but is too slow for large inputs.
  - **Sorted Two-Pointer Approach ($O(n \log n)$ time, $O(1)$ or $O(n)$ space)**: Sorting the array first and using two pointers (left and right). However, sorting alters the original indices, requiring tracking tuples `(value, original_index)`, which negates space savings and increases time complexity due to sorting.
  - **Micro-optimization in Python**: Instead of `for i in range(len(nums)):`, using `for i, num in enumerate(nums):` avoids repeated index lookups (`nums[i]`), resulting in cleaner, slightly faster Python bytecode.
