from typing import List


class Solution:
    def construct2DArray(self, original: List[int], m: int, n: int) -> List[List[int]]:
        if m * n != len(original):
            return []
        mat = [[0] * n for i in range(m)]
        for k in range((m * n)):
            mat[k // n][k % n] = original[k]
        return mat


sn = Solution()
print(sn.construct2DArray([1, 2, 3, 4], 2, 2))
print(sn.construct2DArray([1, 2, 3, 4, 5, 6, 7, 8, 9], 3, 3))
print(sn.construct2DArray([1, 2, 3, 4], 1, 4))
print(sn.construct2DArray([1, 2, 3, 4], 4, 1))
