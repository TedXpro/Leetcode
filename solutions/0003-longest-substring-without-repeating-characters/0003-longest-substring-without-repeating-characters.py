class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 1:
            return 1
        
        memo_location = {}
        answer = 0
        start = 0
        while start < len(s):
            temp = start
            memo_location[s[start]] = start
            for curr in range(start + 1, len(s)):
                if s[curr] in memo_location:
                    answer = max(answer, curr - start)
                    start = memo_location[s[curr]] + 1
                    memo_location = {}
                    break
                memo_location[s[curr]] = curr
            if start == temp:
                break

        return answer if answer >= len(memo_location) else len(memo_location)