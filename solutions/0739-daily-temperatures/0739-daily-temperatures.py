class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        size = len(temperatures)
        answer = [0] * size
        for i in range(size):
            while stack and temperatures[i] > stack[-1][0]:
                _, index = stack.pop()
                answer[index] = i - index
            stack.append((temperatures[i], i))
        
        return answer