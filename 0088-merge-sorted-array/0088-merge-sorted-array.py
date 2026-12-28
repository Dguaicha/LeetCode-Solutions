class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        result = nums1[:m] + nums2
        result.sort()
        for i in range(len(nums1)):
            nums1[i] = result[i]
        return nums1

        