from typing import List


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        prem = []

        cnt = {n: 0 for n in nums}
        for n in nums:
            cnt[n] += 1

        def backtrack():
            if len(prem) == len(nums):
                res.append(prem.copy())
            for n in cnt:
                if cnt[n] > 0:
                    cnt[n] -= 1
                    prem.append(n)
                    backtrack()
                    cnt[n] += 1
                    prem.pop()

        backtrack()
        return res


# Time	O(n * n!)
# Space	O(n * n!)

sn = Solution()
print(sn.permuteUnique([1, 1, 2]))
print(sn.permuteUnique([1, 2, 3, 4]))
