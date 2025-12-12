from typing import List


class Solution:
    def hIndex(self, citations: List[int]) -> int:
        n = len(citations)
        l = 0
        r = n - 1
        while l <= r:
            m = (l + r) // 2
            if citations[m] >= n - m:
                r = m - 1
            else:
                l = m + 1
        return n - l


# Time: O(logN)
# Space: O(1)

sn = Solution()
print(sn.hIndex([0, 1, 3, 5, 6]))
print(sn.hIndex([1, 2, 100]))
