class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        gi = 0
        si = 0
        answer = 0
        while gi < len(g) and si < len(s):  
            if g[gi] <= s[si]:
                answer += 1
                gi += 1
            si += 1
            
        return answer