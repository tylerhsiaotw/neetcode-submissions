class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        Row = len(grid)
        Col = len(grid[0])
        max_a = 0

        def dfs(r, c):
            if r < 0 or r >= Row or c < 0 or c >= Col or grid[r][c] == 0:
                return 0
            grid[r][c] = 0
            left = dfs(r, c - 1)
            right = dfs(r, c + 1)
            up = dfs(r - 1, c)
            down = dfs(r + 1, c)

            return right + left + up + down + 1
        for r in range(Row):
            for c in range(Col):
                if grid[r][c] == 1:
                    max_a = max(max_a, dfs(r, c))
        return max_a
                