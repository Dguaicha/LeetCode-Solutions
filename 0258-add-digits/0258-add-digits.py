class Solution:
    def addDigits(self, num: int) -> int:
        
        total = 0
        while num > 0:
            total += num % 10
            num = num // 10
        
        if total < 10:
            return total

        return self.addDigits(total)


            
    