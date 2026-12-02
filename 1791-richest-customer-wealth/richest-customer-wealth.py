class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:

        max_wealth = 0
        for customer in accounts:
            wealth = 0
            for money in customer:
                wealth = wealth + money
            max_wealth = max(wealth , max_wealth)
        return max_wealth
        