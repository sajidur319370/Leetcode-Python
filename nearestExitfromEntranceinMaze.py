from collections import deque
from typing import List


class Solution:
    def nearestExit(self, maze: List[List[str]], entrance: List[int]) -> int:
        m = len(maze)
        n = len(maze[0])
        q = deque([(entrance[0], entrance[1], 0)])
        visited = {(entrance[0], entrance[1])}
        direction = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        while q:
            r, c, steps = q.popleft()
            for dr, dc in direction:
                if (0 <= dr + r < m and 0 <= dc + c < n
                        and maze[dr + r][dc + c] == "."
                        and (dr + r, dc + c) not in visited):
                    if (dr + r == 0 or dr + r == m - 1
                            or dc + c == 0 or dc + c == n - 1):
                        return steps + 1
                    visited.add((dr + r, dc + c))
                    q.append((dr + r, dc + c, steps + 1))
        return -1


# Time Complexity: O(m * n)
# Space Complexity: O(m * n)

sn = Solution()
print(sn.nearestExit(maze=[["+", "+", ".", "+"], [".", ".", ".", "+"], ["+", "+", "+", "."]], entrance=[1, 2]))
print(sn.nearestExit(maze=[["+", "+", "+"], [".", ".", "."], ["+", "+", "+"]], entrance=[1, 0]))
