from typing import List


class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        count = 0
        sorted_height = sorted(heights)
        for i in range(len(heights)):
            if heights[i] != sorted_height[i]:
                count += 1
        return count


sn = Solution()
print(sn.heightChecker([1, 1, 4, 2, 1, 3]))
print(sn.heightChecker([5, 1, 2, 3, 4]))
