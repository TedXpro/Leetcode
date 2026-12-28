import heapq

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        task_counts = {}
        for task in tasks:
            task_counts[task] = task_counts.get(task, 0) + 1
        
        heap = [-val for val in task_counts.values()]
        heapq.heapify(heap)
        
        answer = 0
        while heap:
            temp_storage = []
            for i in range(n + 1):
                if not heap and not temp_storage:
                    return answer
                if heap:
                    longest_task = -heapq.heappop(heap) - 1
                    if longest_task:
                        temp_storage.append(longest_task)
                answer += 1
            
            for val in temp_storage:
                heapq.heappush(heap, -val)
        
        return answer