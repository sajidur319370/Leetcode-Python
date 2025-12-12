from typing import List


class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        L, R = 0, len(nums) - 1
        while L <= R:
            if nums[L] % 2 and not nums[R] % 2:
                temp = nums[L]
                nums[L] = nums[R]
                nums[R] = temp
                L += 1
                R -= 1
            elif not nums[L] % 2:
                L += 1
            elif nums[R] % 2:
                R -= 1
        return nums


sn = Solution()
print(sn.sortArrayByParity([4, 2, 3, 1]))
print(sn.sortArrayByParity([1, 2, 3, 4]))
print(sn.sortArrayByParity([1, 3, 2, 4]))
print(sn.sortArrayByParity([3, 1, 2, 4]))
print(sn.sortArrayByParity([2, 3, 1, 4, 5, 6, 7, 8, 9]))
