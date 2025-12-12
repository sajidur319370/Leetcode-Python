from collections import defaultdict
from typing import List


class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        res = 0
        for i in range(n):
            p1 = points[i]
            count = defaultdict(int)
            for j in range(i + 1, n):
                p2 = points[j]
                if p1[0] == p2[0]:
                    slope = float('inf')
                else:
                    slope = (p1[1] - p2[1]) / (p1[0] - p2[0])
                count[slope] += 1
                res = max(res, count[slope] + 1)
        return res


sn = Solution()
print(sn.maxPoints([[1, 1], [2, 2], [3, 3]]))
print(sn.maxPoints([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]))
