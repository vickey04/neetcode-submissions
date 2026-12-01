from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        rows = len(grid)
        cols = len(grid[0])
        visited = set()

        def bfs(r, c):
            area = 0
            queue = deque()
            queue.append((r,c))

            while queue:
                (r, c) = queue.popleft()
                if (r >= rows or r < 0 
                or c >= cols or c < 0 
                or (r, c) in visited
                or grid[r][c] == 0):
                    continue
                area += 1
                print(f'Area: {area}')
                visited.add((r,c))
                queue.append((r + 1, c))
                queue.append((r - 1, c))
                queue.append((r, c + 1))
                queue.append((r, c - 1))
            return area

        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visited and grid[r][c] == 1:
                    area = bfs(r, c)
                    maxArea = max(maxArea, area)
        return maxArea