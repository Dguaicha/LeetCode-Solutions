class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        
        i = 0
        num2 = num
        while i < t:
            num2 += 2
            i += 1
        return num2