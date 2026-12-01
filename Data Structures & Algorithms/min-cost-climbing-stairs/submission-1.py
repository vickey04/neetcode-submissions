class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        
        def dfs(i):
            if i < 0:
                return 0
            return (0 if i >= n else cost[i]) + min(dfs(i-1), dfs(i-2))
        
        return dfs(n)

# minCost[i] = cost[i] + min(cost[i - 1], cost [i -2])
#
#
# 
