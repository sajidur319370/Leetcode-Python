from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        i = 0
        j = n
        l_mult = 1
        r_mult = 1
        L = [0] * n
        R = [0] * n
        product = [0] * n
        for i in range(n):
            L[i] = l_mult
            l_mult *= nums[i]
        for i in range(n - 1, -1, -1):
            R[i] = r_mult
            r_mult *= nums[i]
        for i in range(n):
            product[i] = L[i] * R[i]

        return product


s = Solution()
print(s.productExceptSelf([5, 2, 3, 4, 5]))
