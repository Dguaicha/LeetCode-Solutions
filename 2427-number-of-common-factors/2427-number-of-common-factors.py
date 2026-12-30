class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        
        num = 0
        i = 1
        while i <= a and i <= b:
            if a % i ==0 and b % i == 0:
                num +=1
            i +=1
        return num