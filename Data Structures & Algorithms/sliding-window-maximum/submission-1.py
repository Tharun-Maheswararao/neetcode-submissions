class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # left = 0
        # right = k

        # max_li = []

        # while right <= len(nums):
        #     window = nums[left : right]
        #     max_ele = max(window)
        #     max_li.append(max_ele)

        #     left += 1
        #     right += 1
        # return max_li

        dq = deque()
        max_li = []

        for right, num in enumerate(nums):

            while dq and nums[dq[-1]] < num:
                dq.pop()

            dq.append(right)

            if dq[0] <= right - k:
                dq.popleft()
            
            if right >= k - 1:
                max_li.append(nums[dq[0]])
        return max_li
        