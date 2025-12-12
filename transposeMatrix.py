from typing import List


class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        m = len(matrix)
        n = len(matrix[0])
        res = [[0] * m for i in range(n)]
        for i in range(n):
            for j in range(m):
                res[i][j] = matrix[j][i]
        return res


sn = Solution()
print(sn.transpose([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(sn.transpose([[1, 2, 3], [4, 5, 6]]))
print(sn.transpose([[1, 2], [2, 4], [5, 6]]))
