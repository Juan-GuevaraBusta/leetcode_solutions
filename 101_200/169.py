class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        top = 0
        cnt = {}
        for i in range(len(nums)):
            if nums[i] not in cnt:
                cnt[nums[i]] = 1
            else:
                cnt[nums[i]] += 1
                if cnt[nums[i]] >= n/2 + 1:
                    return nums[i]
        return max(cnt, key = cnt.get)
