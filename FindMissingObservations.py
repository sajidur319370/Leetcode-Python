from typing import List


class Solution:
    def missingRolls(self, rolls: List[int], mean: int, n: int) -> List[int]:
        m = len(rolls)
        observed_total = sum(rolls)
        missing_sum = mean * (m + n) - observed_total

        if missing_sum < n or missing_sum > 6 * n:
            return []
        
        base = missing_sum // n
        extra = missing_sum % n

        result = [base] * n
        for i in range(extra):
            result[i] += 1

        return result


# Time: O(n)
# Space: O(n)

sn = Solution()
print(sn.missingRolls(rolls=[3, 2, 4, 3], mean=4, n=2))
print(sn.missingRolls(rolls=[1, 5, 6], mean=3, n=4))
print(sn.missingRolls(rolls=[1, 2, 3, 4], mean=6, n=4))
