class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # current i is the sell value -> prices[i]
        buy = float('inf')
        max_profit = 0
        for i in range(len(prices)): 
            max_profit = max(max_profit, prices[i] - buy)
            buy = min(buy, prices[i])
        return max_profit

# dec 21