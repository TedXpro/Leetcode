import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq_holder = {}
        for num in nums:
            freq_holder[num] = freq_holder.get(num, 0) + 1
        
        heap = []
        for key, value in freq_holder.items():
            heapq.heappush(heap, (value, key))
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [x for _, x in heap]