from typing import List


class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        left, right = 0, len(arr) - 1
        while left <= right:
            mid = (left + right) // 2
            missing = arr[mid] - (mid + 1)
            if missing < k:
                left = mid + 1
            else:
                right = mid - 1
        return left + k


#  Time: O(log n)
#  Space: O(1)

sn = Solution()
print(sn.findKthPositive(arr=[2, 3, 4, 7, 11], k=5))
print(sn.findKthPositive(arr=[1, 2, 3, 4], k=2))
