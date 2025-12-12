from typing import List


class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l, r = 0, len(arr) - k
        while l <= r:
            m = (l + r) // 2
            if x - arr[m] > arr[m + k] - x:
                l = m + 1
            else:
                r = m - 1
        return arr[l:l + k]


# Time:O(log(N-K))
# Space:O(1)


sn = Solution()
print(sn.findClosestElements(arr=[1, 2, 3, 4, 5], k=4, x=3))
print(sn.findClosestElements(arr=[1, 1, 2, 3, 4, 5], k=4, x=-1))
print(sn.findClosestElements([0, 0, 1, 2, 3, 3, 4, 7, 7, 8], 3, 5))
