from collections import Counter
class Solution:
    def fourSumCount(self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]) -> int:
        cnt = 0
        frequency = Counter(a + b for a in nums1 for b in nums2)
        for i in range(len(nums3)):
            for j in range(len(nums4)):
                if frequency[-(nums3[i] + nums4[j])]:
                    cnt += frequency[-(nums3[i] + nums4[j])]
        return cnt


