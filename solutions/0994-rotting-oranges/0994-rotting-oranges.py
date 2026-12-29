from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        
        queue = deque([])
        for row in range(m):
            for col in range(n):
                if grid[row][col] == 2:
                    queue.append((row, col))
        
        minutes = 0
        while queue:
            curr_size = len(queue)
            status = False
            for i in range(curr_size):
                row, col = queue.popleft()
                if row + 1 < len(grid) and grid[row + 1][col] == 1:
                    grid[row + 1][col] = 2
                    queue.append((row + 1, col))
                    status = True
                if row - 1 >= 0 and grid[row - 1][col] == 1:
                    grid[row - 1][col] = 2
                    queue.append((row - 1, col))
                    status = True
                if col + 1 < len(grid[0]) and grid[row][col + 1] == 1:
                    grid[row][col + 1] = 2
                    queue.append((row, col + 1))
                    status = True
                if col - 1 >= 0 and grid[row][col - 1] == 1:
                    grid[row][col - 1] = 2
                    queue.append((row, col - 1))
                    status = True
            if status:
                minutes += 1
        
        for row in range(m):
            for col in range(n):
                if grid[row][col] == 1:
                    return -1
        
        return minutes