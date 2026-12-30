class Solution:
    def pivotInteger(self, n: int) -> int:
        
        total1 = 0
        total2 = n
        for i in range(1, n + 1):
            total1 += i
            total2= 0
            for j in range(i, n + 1):
                total2 += j
            if total2 == total1:
                return i
        return -1
            
    
