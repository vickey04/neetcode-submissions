class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [ [0] * 2 for _ in range(n + 1)]
        dp[n - 1][0] = prices[n - 1] 
        dp[n - 1][1] = 0 

        for i in range(n - 2, -1, -1):
            for isBuy in [True, False]:
                if isBuy:
                    bought = dp[i + 1][0] - prices[i]
                    cooldown = dp[i + 1][1]
                    dp[i][1] = max(bought, cooldown)
                else:
                    sold = dp[i + 2][1] + prices[i]
                    cooldown = dp[i + 1][0]
                    dp[i][0] = max(sold, cooldown)
        
        return dp[0][1]



