from typing import List


class Solution:
    def canMakeArithmeticProgression(self, arr: List[int]) -> bool:
        arr.sort()
        diff = arr[1] - arr[0]
        for i in range(1, len(arr) - 1):
            if arr[i + 1] - arr[i] != diff:
                return False
        return True


# Time:O(N*logN)
# Space:O(1)


sn = Solution()
print(sn.canMakeArithmeticProgression([3, 5, 1]))
print(sn.canMakeArithmeticProgression([1, 2, 4]))
