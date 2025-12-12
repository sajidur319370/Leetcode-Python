from typing import List


class Solution:
    def binary_search_right(self, arr, target):
        lo, hi = 0, len(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] <= target:
                lo = mid + 1
            else:
                hi = mid
        return lo

    def longestObstacleCourseAtEachPosition(self, obstacles: List[int]) -> List[int]:
        sub = []
        res = []
        for obstacle in obstacles:
            idx = self.binary_search_right(sub, obstacle)
            if idx == len(sub):
                sub.append(obstacle)
            else:
                sub[idx] = obstacle
            res.append(idx + 1)
        return res


# Time:O(N*LogN)
# Space:O(N)

sn = Solution()
print(sn.longestObstacleCourseAtEachPosition([1, 2, 3, 2]))
print(sn.longestObstacleCourseAtEachPosition([2, 2, 1]))
print(sn.longestObstacleCourseAtEachPosition([3, 1, 5, 6, 4, 2]))
