class Solution:
    def climbStairs(self, n: int) -> int:
        cache = [-1] * n
        def dfs(n):
            if n <= 1:
                return 1
            if cache[n-1] != -1:
                return cache[n-1]   
            val = dfs(n-1) + dfs(n-2)
            cache[n-1] = val
            return val
        return dfs(n)

    

      