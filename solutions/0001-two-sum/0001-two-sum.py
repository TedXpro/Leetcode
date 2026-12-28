class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        temp = {}
        for i in range(len(nums)):
            curr = target - nums[i]
            if curr in temp:
                return [i, temp[curr]]
            temp[nums[i]] = i
        
        return []