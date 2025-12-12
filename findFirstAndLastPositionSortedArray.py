from typing import List


class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        left_idx = self._binary_search(nums, target, True)
        right_idx = self._binary_search(nums, target, False)

        return [left_idx, right_idx]

    def _binary_search(self, arr, target, left_bias):
        idx = -1
        l = 0
        r = len(arr) - 1
        while l <= r:
            mid = l + ((r - l) // 2)
            if target > arr[mid]:
                l = mid + 1
            elif target < arr[mid]:
                r = mid - 1
            else:
                idx = mid
                if left_bias:
                    r = mid - 1
                else:
                    l = mid + 1
        return idx


sn = Solution()
print(sn.searchRange(nums=[5, 7, 7, 8, 8, 10], target=8))
print(sn.searchRange(nums=[5, 7, 7, 8, 8, 10], target=10))
print(sn.searchRange(nums=[5, 7, 7, 8, 8, 10], target=6))
