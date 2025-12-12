from typing import List


class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort()
        res = [points[0]]
        cnt = 1
        for i in range(1, len(points)):
            if res[-1][1] >= points[i][0]:
                if res[-1][1] >= points[i][1]:
                    res[-1] = points[i]
            else:
                cnt += 1
                res.append(points[i])
        return cnt


# Time:O(N*logN)
# Space:O(N)

sn = Solution()
print(sn.findMinArrowShots(points=[[10, 16], [2, 8], [1, 6], [7, 12]]))
print(sn.findMinArrowShots(points=[[1, 2], [3, 4], [5, 6], [7, 8]]))
print(sn.findMinArrowShots(points=[[1, 2], [2, 3], [3, 4], [4, 5]]))
