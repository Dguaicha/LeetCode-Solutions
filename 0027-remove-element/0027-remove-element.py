class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:

        
        k = 0
        for j in range(len(nums)):
            for i in range(len(nums)-1):
                if nums[i] == val:
                    temp = nums[i]
                    nums[i] = nums[i + 1]
                    nums[i + 1] = temp
        for x in nums:
            if x == val:
                break
            k +=1
        return k