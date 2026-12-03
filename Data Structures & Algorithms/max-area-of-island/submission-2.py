class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROW = len(grid)
        COL = len(grid[0])


        visited = set()

        res = 0
        def search(r, c):
            if r < 0 or c < 0 or r >= ROW or c >= COL or grid[r][c] == 0:
                return 0
            grid[r][c] = 0
            
            return (1 + search(r + 1, c) +
                        search(r - 1, c) +
                        search(r, c + 1) +
                        search(r, c - 1))



        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] != 0:
                    
                    res = max(search(r,c), res)



        return res