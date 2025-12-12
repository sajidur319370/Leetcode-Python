from collections import deque
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        EMPTY, FRESH, ROTTEN = 0, 1, 2
        m, n = len(grid), len(grid[0])
        num_oranges = 0
        or_queue = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == ROTTEN:
                    or_queue.append((i, j))
                elif grid[i][j] == FRESH:
                    num_oranges += 1

        if num_oranges == 0:
            return 0

        num_minutes = -1
        while or_queue:
            q_len = len(or_queue)
            num_minutes += 1
            for _ in range(q_len):
                i, j = or_queue.popleft()
                for r, c in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
                    if 0 <= r < m and 0 <= c < n and grid[r][c] == FRESH:
                        grid[r][c] = ROTTEN
                        or_queue.append((r, c))
                        num_oranges -= 1
        if num_oranges == 0:
            return num_minutes
        else:
            return -1
        # TIME:O(M*N)


sn = Solution()
print(sn.orangesRotting([[2, 1, 2], [1, 1, 0], [0, 1, 1]]))
