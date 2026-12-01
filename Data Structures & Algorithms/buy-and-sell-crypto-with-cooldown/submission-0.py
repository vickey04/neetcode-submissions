class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        cache = {}
        
        def dfs(i, isBuy):
            if i >= n:
                return 0

            if (i, isBuy) in cache:
                return cache[(i, isBuy)]

            if isBuy:
                cache[(i, isBuy)] = max(dfs(i + 1, False) - prices[i], dfs(i + 1, True))
            else:
                cache[(i, isBuy)] = max(dfs(i + 2, True) + prices[i], dfs(i + 1, False))
            
            return cache[(i, isBuy)]
        
        return dfs(0, True)

