class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        
        i = 0
        num1 , num2 = num, num
        while i < t:
            num1 += 1
            num2 += 2
            i += 1
        return num2