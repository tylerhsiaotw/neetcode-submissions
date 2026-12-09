from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        Col = len(grid[0])
        Row = len(grid)
        count = 0

        def bfs(r, c):
            grid[r][c] = "0"
            q = deque()
            q.append((r, c))

            dirc = [(1, 0), (0, 1), (-1, 0), (0, -1)]

            while q:
                row, col = q.popleft()
                for dr, dc in dirc:
                    nr = dr + row
                    nc = dc + col

                    if 0 <= nr < Row and 0 <= nc < Col and grid[nr][nc] == "1":
                        grid[nr][nc] = "0"
                        q.append((nr, nc))
        for r in range(Row):
            for c in range(Col):
                if grid[r][c] == "1":
                    count += 1
                    bfs(r, c)
        return count

        