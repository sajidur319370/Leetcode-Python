from math import floor
from typing import List


class Solution:
    def imageSmoother(self, img: List[List[int]]) -> List[List[int]]:
        m = len(img)
        n = len(img[0])
        res = [[0] * n for i in range(m)]

        for i in range(m):
            for j in range(n):
                total = 0
                cnt = 0
                for r in range(i - 1, i + 2):
                    for c in range(j - 1, j + 2):
                        if r < 0 or r == m or c < 0 or c == n:
                            continue
                        total += img[r][c]
                        cnt += 1
                res[i][j] = floor(total / cnt)

        return res


sn = Solution()
print(sn.imageSmoother([[100, 200, 100], [200, 50, 200], [100, 200, 100]]))
