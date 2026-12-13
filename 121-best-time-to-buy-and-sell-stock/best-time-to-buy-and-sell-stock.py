class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_profit = float('inf')
        max_profit = 0

        for i in range(len(prices)):
            min_profit = min(min_profit , prices[i])
            profit = prices[i] - min_profit
            max_profit = max(max_profit , profit)
        return max_profit
        