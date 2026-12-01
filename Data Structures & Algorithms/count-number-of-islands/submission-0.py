class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        visited = set()
        rows = len(grid)
        cols = len(grid[0])

        def dfs(r, c):
            if ((r >= rows or r < 0) 
            or (c >= cols or c < 0) 
            or (r, c) in visited 
            or grid[r][c] == '0'):
                return
            visited.add((r,c))
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)


        for r in range(rows):
            for c in range(cols):
                if (r, c) in visited or grid[r][c] == '0':
                    continue
                islands += 1
                dfs(r, c)

        return islands

# grid=[["1","1","0","0","1"],
#       ["1","1","0","0","1"],
#       ["0","0","1","0","0"],
#       ["0","0","0","1","1"]]
