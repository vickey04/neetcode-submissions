class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        cache = [-1] * n

        def dfs(i):
            if i < 0:
                return 0
            if i >= n:
                return min(dfs(i-1), dfs(i-2))
            else:
                if cache[i] != -1:
                    return cache[i]
                total = cost[i] + min(dfs(i-1), dfs(i-2))
                cache[i] = total
            return total

        return dfs(n)

# minCost[i] = cost[i] + min(cost[i - 1], cost [i -2])
#
#
# 
