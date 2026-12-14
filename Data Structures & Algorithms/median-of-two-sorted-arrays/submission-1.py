class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a = sorted(nums1 + nums2)
        
        if len(a) % 2 == 0:
            mid = len(a) // 2
            return (a[mid] + a[mid - 1]) / 2
        else:
            mid = len(a) // 2
            return a[mid]

        return 3.0
        