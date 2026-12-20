class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        seen = set()

        def dfs(r, c):
            if (
                0 <= r < len(grid) and
                0 <= c < len(grid[0]) and
                (r, c) not in seen and
                grid[r][c] == "1"
            ):
                seen.add((r, c))
                dfs(r + 1, c)
                dfs(r, c + 1)
                dfs(r, c - 1)
                dfs(r - 1, c)
            return


        res = 0

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r, c) not in seen:
                    res += 1
                    dfs(r, c)
                
        return res