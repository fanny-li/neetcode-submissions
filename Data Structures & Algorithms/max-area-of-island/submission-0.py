class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        maxArea = 0

        def dfs(row, col):
            if row < 0 or col < 0 or row >= rows or col >= cols:
                return 0
            if grid[row][col] == 0:
                return 0
            if grid[row][col] == 1:
                grid[row][col] = 0
                area = 1
                area += dfs(row + 1, col) + dfs(row, col + 1) + dfs(row - 1, col) + dfs(row, col - 1)
                return area
                
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    curArea = dfs(row, col)
                    maxArea = max(maxArea, curArea)
        
        return maxArea
