class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        nums1[:] = nums1[:m]
        print(nums1)
        i = 0
        j = 0
        while i < len(nums1) and j < len(nums2):
            if nums2[j] <= nums1[i]:
                nums1.insert(i, nums2[j])
                j += 1
            i += 1
        while j < len(nums2):
            nums1.append(nums2[j])
            j += 1

