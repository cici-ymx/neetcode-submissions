class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        buy = float("inf")
        for i in range(len(prices)): # assume price[i] is sell price
            buy = min(buy, prices[i])
            profit = prices[i] - buy
            max_profit = max(max_profit, profit)
        return max_profit