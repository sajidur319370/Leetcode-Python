from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        n = len(height)
        L = 0
        R = n - 1
        max_area = 0

        while L < R:
            w = R - L
            h = min(height[L], height[R])
            area = w * h
            max_area = max(max_area, area)
            if height[L] < height[R]:
                L += 1
            elif height[L] > height[R]:
                R -= 1
            else:
                L += 1
                R -= 1
        return max_area


s = Solution()
print(s.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))
