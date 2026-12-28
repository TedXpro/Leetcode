import heapq

class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heap = [-x for x in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            first_largest = -heapq.heappop(heap)
            second_largest = -heapq.heappop(heap)
            difference = first_largest - second_largest
            if difference > 0:
                heapq.heappush(heap, -difference)
        
        return -heap[0] if heap else 0