class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        last = 0
        secondLast = 0 
        total = 0
        
        for i in range(2, n + 1):
            total = min(cost[i - 1] + last, cost[i - 2] + secondLast)
            temp = last
            secondLast = last
            last = total
        
        return total

# minCost[i] = cost[i] + min(cost[i - 1], cost [i -2])
#
#
# 
