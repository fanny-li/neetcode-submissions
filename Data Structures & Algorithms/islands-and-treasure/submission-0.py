class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        queue = deque()
        moves = 1
        rows, cols = len(grid), len(grid[0])

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    queue.append((row, col))
    
        while queue: 
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] == -1 or grid[nr][nc] == 0: 
                        continue
                    elif grid[nr][nc] == 2147483647:
                        queue.append((nr, nc))
                        grid[nr][nc] = moves
            moves += 1
    