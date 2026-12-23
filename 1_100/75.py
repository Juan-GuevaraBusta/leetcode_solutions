class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(len(nums)):
            j = len(nums) - 1
            while j > i:
                if nums[i] > nums[j]:
                    nums[i], nums[j] = nums[j], nums[i]
                j -= 1

