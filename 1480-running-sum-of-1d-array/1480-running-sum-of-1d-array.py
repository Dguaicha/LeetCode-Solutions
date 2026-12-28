class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        
        runningSum = []
        total = nums[0]
        for i in range(1, len(nums)):
            runningSum.append(total)
            total += nums[i]
        runningSum.append(total)
        return runningSum
        
            