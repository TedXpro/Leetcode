class Solution:
    def __init__(self):
        self.seen = None
    
    def numIslands(self, grid: List[List[str]]) -> int:
        self.seen = set()
        m = len(grid)
        n = len(grid[0])
        answer = 0
        for row in range(m):
            for col in range(n):
                if grid[row][col] == '0' or (row, col) in self.seen:
                    continue
                answer += 1
                self.spread_and_check(row, col, grid)
        
        return answer

    def spread_and_check(self, row: int, col: int, grid: List[List[str]]):
        if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]):
            return
        if grid[row][col] == '0' or (row, col) in self.seen:
            return
        self.seen.add((row, col))
        self.spread_and_check(row + 1, col, grid)
        self.spread_and_check(row - 1, col, grid)
        self.spread_and_check(row, col + 1, grid)
        self.spread_and_check(row, col - 1, grid)

        return