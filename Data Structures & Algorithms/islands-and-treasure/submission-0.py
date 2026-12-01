class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])

        queue = deque()
        visited = set()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r, c))
        
        distance = 0
        while queue:
            for i in range(len(queue)):
                r, c = queue.popleft()
                if (r < 0 or r >= rows or c < 0 or c >= cols 
                or (r, c) in visited
                or grid[r][c] == -1):
                    continue

                if grid[r][c] > 0:
                    grid[r][c] = distance
                visited.add((r, c))

                queue.append((r, c + 1))
                queue.append((r, c - 1))
                queue.append((r + 1, c))
                queue.append((r - 1, c))
            distance += 1
    