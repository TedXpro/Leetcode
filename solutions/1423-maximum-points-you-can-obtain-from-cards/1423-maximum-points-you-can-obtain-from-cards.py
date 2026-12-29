class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        total = 0
        end = 0
        size = len(cardPoints)
        while end < size:
            total += cardPoints[end]
            if end + 1 == k:
                break
            end += 1
        if k >= size:
            return total
        
        backPtr = size - 1
        answer = total
        while end >= 0:
            total = total - cardPoints[end] + cardPoints[backPtr - size]
            answer = max(answer, total)
            end -= 1
            backPtr -= 1
        
        return answer