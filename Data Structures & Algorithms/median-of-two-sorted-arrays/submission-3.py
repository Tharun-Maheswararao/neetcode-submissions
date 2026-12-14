class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        small_arr, big_arr = nums1, nums2
        total = len(nums1) + len(nums2)
        half = total // 2

        if len(big_arr) < len(small_arr):
            small_arr, big_arr = big_arr, small_arr
        
        left = 0
        right = len(small_arr) - 1

        while True:
            i = (left + right) // 2
            j = half - i - 2

            small_left = small_arr[i] if i >= 0 else float("-infinity")
            small_right = small_arr[i + 1] if (i + 1) < len(small_arr) else float("infinity")
            big_left = big_arr[j] if j >= 0 else float("-infinity")
            big_right = big_arr[j + 1] if (j + 1) < len(big_arr) else float("infinity")

            if small_left <= big_right and big_left <= small_right:
                if total % 2:
                    return min(small_right, big_right)
                
                return (max(small_left, big_left) + min(small_right, big_right)) / 2
            elif small_left > big_right:
                right = i - 1
            else:
                left = i + 1
        

        