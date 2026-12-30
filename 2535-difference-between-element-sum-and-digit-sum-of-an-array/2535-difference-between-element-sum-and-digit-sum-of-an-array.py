class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        
        x = 0
        y = 0

        for num in nums:
            x += num
            while num > 0:
                y += num % 10
                num = num // 10
        return abs(x - y)