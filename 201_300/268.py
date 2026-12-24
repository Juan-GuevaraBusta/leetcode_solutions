class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nset = set(nums)
        i = 0
        while i <= len(nums):
            if i not in nset:
                return i
            i += 1
        return i
