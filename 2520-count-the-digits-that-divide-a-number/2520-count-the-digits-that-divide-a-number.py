class Solution:
    def countDigits(self, num: int) -> int:
        
        count = 0
        NUM = num
        while NUM > 0:
            re = NUM % 10
            if num % re == 0:
                count += 1
            NUM = NUM // 10
        return count