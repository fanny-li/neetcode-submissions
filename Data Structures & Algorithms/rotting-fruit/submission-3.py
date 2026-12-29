class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        fresh, minutes = 0, 0
        rows, cols = len(grid), len(grid[0])

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 2:
                    queue.append((row, col))
                elif grid[row][col] == 1:
                    fresh += 1
        
        while queue and fresh > 0:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for i, j in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if i < 0 or j < 0 or i >= rows or j >= cols or grid[i][j] == 0: 
                        continue
                    elif grid[i][j] == 1:
                        grid[i][j] = 2
                        queue.append((i, j))
                        fresh -= 1
            minutes += 1
        
        return minutes if fresh == 0 else -1  