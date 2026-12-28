class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        
        wealth = 0

        for i in range(len(accounts)):
            total = 0
            for money in accounts[i]:
                total += money
                if total > wealth:
                    wealth = total
        return wealth