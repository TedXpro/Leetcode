class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)
        answer = 0
        while high >= low:
            mid = (high + low) // 2
            if self.check_k(mid, h, piles):
                high = mid - 1
                answer = mid
            else:
                low = mid + 1
        return answer

    def check_k(self, k: int, h: int, piles: list[int]) -> bool:
        hours_spent = 0
        for pile in piles:
            rem = 0 if pile % k == 0 else 1
            hours_spent += ((pile // k) + rem)
        
        return hours_spent <= h