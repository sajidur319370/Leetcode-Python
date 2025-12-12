from typing import List


class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        res = [0]
        for g in gain:
            res.append(g + res[-1])
        return max(res)


sn = Solution()
print(sn.largestAltitude([-5, 1, 5, 0, -7]))
print(sn.largestAltitude([-4, -3, -2, -1, 4, 3, 2]))
