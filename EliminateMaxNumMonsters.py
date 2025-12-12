import math
from typing import List


class Solution:
    def eliminateMaximum(self, dist: List[int], speed: List[int]) -> int:
        minuteToReach = []
        res = 0
        for d, s in zip(dist, speed):
            minute = math.ceil(d / s)
            minuteToReach.append(minute)
        minuteToReach.sort()
        for minute in range(len(minuteToReach)):
            if minute >= minuteToReach[minute]:
                return res

            res += 1
        return res


# Time: O(n Log N)
# Space: O(N)

sn = Solution()
print(sn.eliminateMaximum(dist=[1, 3, 4], speed=[1, 1, 1]))
print(sn.eliminateMaximum(dist=[3, 2, 4], speed=[5, 3, 2]))
