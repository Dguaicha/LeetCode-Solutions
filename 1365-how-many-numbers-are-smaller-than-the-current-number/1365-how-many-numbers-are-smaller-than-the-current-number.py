class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        
        result = []

        for i in range(len(nums)):
            current = nums[i]
            total = 0
            for j in range(len(nums)):
                if nums[j] < nums[i]:
                    total +=1 
            result.append(total)

        return result