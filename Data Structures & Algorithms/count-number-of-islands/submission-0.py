class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROW = len(grid)
        COL = len(grid[0])

        visited = set()

        res = 0
        def search(r, c):
            if r < 0 or c < 0 or r > ROW - 1 or c > COL-1 or grid[r][c] == "0":
                return

            if grid[r][c] == "1":
                grid[r][c] = "0"

            visited.add((r,c))

            search(r + 1, c)
            search(r - 1, c)
            search(r, c + 1)
            search(r, c - 1)



        for r in range(ROW):
            for c in range(COL):
                if (r,c) not in visited and grid[r][c] == "1":
                    search(r,c)
                    res += 1

        return res



        
        