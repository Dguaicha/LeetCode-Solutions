class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        
        answer = []
        leftsum = 0
        rightsum = 0
        for i in range(len(nums)):
            leftsum += nums[i]
            for j in range(i, len(nums)):
                rightsum += nums[j]
            answer.append(abs(leftsum - rightsum))
            rightsum = 0
        return answer
        