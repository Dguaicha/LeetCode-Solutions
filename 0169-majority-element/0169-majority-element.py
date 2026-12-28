class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums) // 2

        counts = {}
        for num in nums:
            if num in counts:
                counts[num] += 1
            else:
                counts[num] = 1
        for key in counts:
            if counts[key] > n:
                return key