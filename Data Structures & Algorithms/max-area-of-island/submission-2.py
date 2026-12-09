class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        Row = len(grid)
        Col = len(grid[0])
        max_val = 0

        def dfs(r, c):
            if r < 0 or r >= Row or c < 0 or c >= Col or grid[r][c] == 0:
                return 0
            grid[r][c] = 0

            up = dfs(r - 1, c)
            down = dfs(r + 1, c)
            left = dfs(r, c - 1)
            right = dfs(r, c + 1)
            return 1 + left + right + up + down 
        for r in range(Row):
            for c in range(Col):
                if grid[r][c] == 1:
                    max_val = max(max_val, dfs(r, c))
        return max_val

        
        