class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        prevBuy, prevSell = 0, 0
        prevToPrevBuy = 0

        for i in range(n - 1, -1, -1):
            buy = max(prevSell - prices[i], prevBuy) 
            sell = max(prevToPrevBuy + prices[i], prevSell)
            prevSell = sell
            prevToPrevBuy = prevBuy
            prevBuy = buy
        
        return prevBuy



