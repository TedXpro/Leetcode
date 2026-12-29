class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = {0: 1}
        total = 0
        answer = 0
        for num in nums:
            total += num
            earlier = total - k
            if earlier in seen:
                answer += seen[earlier]
            seen[total] = seen.get(total, 0) + 1
        
        return answer