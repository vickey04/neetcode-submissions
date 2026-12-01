class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        minCost = 0
        lastCost = 0
        secondLastCost = 0

        for i in range(len(cost) + 1):
            minCost =  (0 if i >= len(cost) else cost[i]) + min(lastCost, secondLastCost)
            temp = lastCost
            secondLastCost = lastCost
            lastCost = minCost   

        return minCost

# minCost[i] = cost[i] + min(cost[i - 1], cost [i -2])
#
#
# 
