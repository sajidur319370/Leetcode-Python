from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # let single is z
        # Math  sum all [x,x,x,y,y,y,z] = 3x+3y+z
        # set sum all ([x,y,z]) = x+y+z = 3(x+y+z) = 3x+3y+3z
        # subtract  (3x+3y+3z) - (3x-3y+z) = 2z
        # 2z // 2 = z
        sum_all = sum(nums)
        set_sum_all = sum(set(nums))
        res = ((3 * set_sum_all) - sum_all) // 2
        return res


sn = Solution()
print(sn.singleNumber([0, 1, 0, 1, 0, 1, 99]))
