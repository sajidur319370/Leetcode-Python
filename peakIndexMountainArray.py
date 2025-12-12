from typing import List


class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        l, r = 0, len(arr) - 1
        while l <= r:
            m = (l + r) // 2
            if arr[m] < arr[m + 1]:
                l = m + 1
            elif arr[m] > arr[m + 1]:
                r = m - 1
        return l


# Time:O(LogN)
# Space:O(1)

sn = Solution()
print(sn.peakIndexInMountainArray([0, 1, 0]))
print(sn.peakIndexInMountainArray([0, 2, 1, 0]))
print(sn.peakIndexInMountainArray([0, 10, 5, 2]))
