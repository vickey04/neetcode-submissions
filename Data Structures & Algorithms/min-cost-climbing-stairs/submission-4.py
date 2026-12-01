class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        cache = [-1] * n

        def dfs(i):
            if i >= n:
                return 0
            if cache[i] != -1:
                return cache[i]
            total = cost[i] + min(dfs(i+1), dfs(i+2))
            cache[i] = total  
            return total

        return min(dfs(0), dfs(1))

# minCost[i] = cost[i] + min(cost[i - 1], cost [i -2])
#
#
# 
