from typing import List


class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        n = len(nums)
        pref_sum_begin = [0] * n
        pref_sum_end = [0] * n
        for i in range(1, n):
            pref_sum_begin[i] = nums[i - 1] + pref_sum_begin[i - 1]
        for i in range(n - 2, -1, -1):
            pref_sum_end[i] = nums[i + 1] + pref_sum_end[i + 1]

        for i in range(n):
            if pref_sum_begin[i] == pref_sum_end[i]:
                return i
        return -1


sn = Solution()
print(sn.pivotIndex([1, 7, 3, 6, 5, 6]))
