class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        
        num = [0]+digits
        length = len(digits)
        operand = [0]*length
        operand.append(1)
        carry = 0
        
        for i in range(len(num)- 1, -1, -1):
            total = num[i] + operand[i] + carry
            if total == 10:
                num[i] = 0
                carry = 1
            else:
                carry = 0
                num[i] = total
        if num[0] == 0:
            return num[1:]
        return num
        


        


        