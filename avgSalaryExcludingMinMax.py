from typing import List


class Solution:
    def average(self, salary: List[int]) -> float:
        n = len(salary)
        max_sal = max(salary)
        min_sal = min(salary)
        total = sum(salary)
        exclude = total - min_sal - max_sal
        avg_sal = exclude / (n - 2)
        return avg_sal


# Time:O(N)
# Space:O(1)

sn = Solution()
print(sn.average(salary=[4000, 3000, 1000, 2000]))
print(sn.average(salary=[1000, 2000, 3000]))
