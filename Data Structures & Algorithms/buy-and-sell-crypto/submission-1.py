class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = float('inf')
        max_profit = 0
        for i in range(len(prices)): # let price[i] be selling price
            max_profit = max(max_profit, prices[i] - buy) 
            buy = min(buy, prices[i]) 
        return max_profit