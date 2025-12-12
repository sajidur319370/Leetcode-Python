from typing import List


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        sol = []
        ans = []
        n = len(candidates)

        def backtrack(i, sum):
            if sum == target:
                ans.append(sol[:])
                return
            if i == n or sum > target:
                return

            backtrack(i + 1, sum)
            sol.append(candidates[i])
            backtrack(i, sum + candidates[i])
            sol.pop()

        backtrack(0, 0)
        return ans


sn = Solution()
print(sn.combinationSum([2, 3, 5], 8))
