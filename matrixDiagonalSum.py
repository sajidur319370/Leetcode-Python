from typing import List


class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        n = len(mat)
        sum = 0
        if n == 1:
            return mat[0][0]
        elif n % 2:
            for i in range(n):
                if (n - 1 - i, i) == (i, i):
                    sum += mat[i][i]
                else:
                    sum += mat[i][i] + mat[n - 1 - i][i]
        else:
            for i in range(n):
                sum += mat[i][i] + mat[n - 1 - i][i]
        return sum


sn = Solution()
print(sn.diagonalSum([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]]))
print(sn.diagonalSum([[1, 1, 1], [1, 1, 1], [1, 1, 1]]))
print(sn.diagonalSum([[1, 1], [1, 1]]))
print(sn.diagonalSum([[1]]))
