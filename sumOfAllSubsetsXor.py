from typing import List


class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        subsets = [[]]  # start with empty set
        for num in nums:
            subsets += [curr + [num] for curr in subsets]
        res = 0
        for set in subsets:
            xor_sum = 0
            for num in set:
                xor_sum ^= num
            res += xor_sum

        return res


sn = Solution()
print(sn.subsetXORSum([1, 3]))
print(sn.subsetXORSum([5, 1, 6]))
