class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums3 = sorted(nums1 + nums2)
        mid = len(nums3) // 2

        if len(nums3) % 2 == 1:
            return nums3[mid]
        else: 
            return (nums3[mid -1] + nums3[mid]) /2

        