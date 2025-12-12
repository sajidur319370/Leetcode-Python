from collections import deque
from typing import List


class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        direction = [[0, 1], [0, -1], [1, 0], [-1, 0], [1, 1], [-1, -1], [1, -1], [-1, 1]]
        visit = set()
        q = deque([(0, 0, 1)])
        n = len(grid)
        while q:
            r, c, length = q.popleft()
            if min(r, c) < 0 or max(r, c) >= n or grid[r][c]:
                continue
            if r == n - 1 and c == n - 1:
                return length
            for dr, dc in direction:
                if (r + dr, c + dc) not in visit:
                    visit.add((r + dr, c + dc))
                    q.append((r + dr, c + dc, length + 1))
        return -1


sn = Solution()
print(sn.shortestPathBinaryMatrix([[0, 0, 0], [1, 1, 0], [1, 1, 0]]))
print(sn.shortestPathBinaryMatrix([[1, 0, 0], [1, 1, 0], [1, 1, 0]]))
