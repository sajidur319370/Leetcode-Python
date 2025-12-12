from typing import List


class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:

        res = []

        def backtrack(num, target, combination):
            if len(combination) == k:
                if target == 0:
                    res.append(combination)
                return
            for x in range(num + 1, 10):
                if x <= target:
                    backtrack(x, target - x, combination + [x])

        backtrack(0, n, [])
        return res


# Time Complexity: O(C(9, k) * k)
# Space Complexity: O(C(9, k) * k)

sn = Solution()
print(sn.combinationSum3(3, 9))
