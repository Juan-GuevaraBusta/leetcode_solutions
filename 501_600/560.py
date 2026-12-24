from collections import Counter
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        cnt = 0
        sum_count=Counter({0: 1})
        curr_sum = 0

        for num in nums:
            curr_sum += num
            cnt += sum_count[curr_sum - k]
            sum_count[curr_sum] += 1
        return cnt

