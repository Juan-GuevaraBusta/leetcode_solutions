class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nset = set(nums)
        ans = 0
        for num in nset:
            curr = num
            s = 1
            if curr - 1 not in nset:
                while curr + 1 in nset:
                    s += 1
                    curr += 1
                ans = max(ans, s)
        return ans


