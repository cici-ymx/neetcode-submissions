class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        buy = float("inf")

        for i in range(len(prices)):
            buy = min(buy, prices[i]) # assume price[i] is sell price
            profit = prices[i] - buy
            max_profit = max(max_profit, profit)

        return max_profit

