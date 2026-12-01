class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        cache = [ [0] * (n + 1) for i in range(m + 1) ]
        cache[m-1][n-1] = 1

        for r in range((m - 1), -1, -1):
            for c in range((n - 1), -1, -1):
                cache[r][c] += cache[r][c + 1] + cache[r + 1][c]
        
        return cache[0][0]
