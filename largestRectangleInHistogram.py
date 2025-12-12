from typing import List


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        stk = []
        max_area = 0
        for i, height in enumerate(heights):
            start = i
            while stk and height < stk[-1][0]:
                h, j = stk.pop()
                w = i - j
                max_area = max(max_area, w * h)
                start = j
            stk.append((height, start))
        while stk:
            height, j = stk.pop()
            width = n - j
            max_area = max(max_area, width * height)

        return max_area


sn = Solution()
print(sn.largestRectangleArea([2, 1, 5, 6, 2, 3]))
