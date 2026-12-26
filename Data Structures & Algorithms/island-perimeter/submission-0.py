class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        lands = 0
        boundaries = 0

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    lands += 1
                    if (i + 1) < len(grid) and grid[i + 1][j] == 1:
                        boundaries += 1
                    if (j + 1) < len(grid[i]) and grid[i][j + 1] == 1: 
                        boundaries += 1

        return (lands * 4) - (boundaries * 2)