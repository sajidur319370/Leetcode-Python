from typing import List, Counter


class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        cnt = Counter(nums)

        for key, value in cnt.items():
            if value % 2:
                return False
        return True


sn = Solution()
print(sn.divideArray([3, 2, 3, 2, 2, 2]))
print(sn.divideArray([3, 2, 3, 2, 2, 2, 3]))
