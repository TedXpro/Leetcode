class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        min_subarray = float(inf)
        start = 0
        end = 0
        curr_sum = 0
        while start < len(nums) and end < len(nums):
            while end < len(nums) and curr_sum < target:
                curr_sum += nums[end]
                end += 1
            while curr_sum >= target and start < len(nums):
                min_subarray = min(min_subarray, end - start)
                curr_sum -= nums[start]
                start += 1
                
        return min_subarray if min_subarray != float(inf) else 0