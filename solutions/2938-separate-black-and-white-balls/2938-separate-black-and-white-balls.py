class Solution:
    def minimumSteps(self, s: str) -> int:
        ones = 0
        minimum_swaps = 0
        for ch in s:
            if ch == '0':
                minimum_swaps += ones
            else:
                ones += 1
        return minimum_swaps