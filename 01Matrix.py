from collections import deque
from typing import List


class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        m = len(mat)
        n = len(mat[0])
        res = [[float('inf')] * n for _ in range(m)]
        q = deque()
        for r in range(m):
            for c in range(n):
                if mat[r][c] == 0:
                    res[r][c] = 0
                    q.append((r, c))
        direction = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        while q:
            r, c = q.popleft()
            for dr, dc in direction:
                if (0 <= dr + r < m
                        and
                        0 <= dc + c < n
                        and
                        res[dr + r][dc + c] > res[r][c] + 1
                ):
                    res[dr + r][dc + c] = res[r][c] + 1
                    q.append((dr + r, dc + c))
        return res


sn = Solution()
print(sn.updateMatrix([[0, 0, 0], [0, 1, 0], [1, 1, 1]]))
