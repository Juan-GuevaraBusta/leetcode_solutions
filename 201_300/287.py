class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        slow = nums[0]
        fast = nums[nums[0]]
        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]
        head = 0
        meet = slow
        while head != meet:
            head = nums[head]
            meet = nums[meet]
        return meet


