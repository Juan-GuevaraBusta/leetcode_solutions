from collections import Counter
class Solution:
    def frequencySort(self, s: str) -> str:
        letters = Counter(s)
        max_heap = []
        for let, freq in letters.items():
            heapq.heappush_max(max_heap, (freq, let))
        ans = ''
        while max_heap:
            freq, let = heapq.heappop_max(max_heap)
            ans += let * freq
        return ans
        
