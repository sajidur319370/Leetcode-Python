from collections import deque
from typing import List, Any


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> list[tuple[Any, Any]]:
        pq = deque()
        p_seen = set()

        aq = deque()
        a_seen = set()

        m = len(heights)
        n = len(heights[0])

        for j in range(n):
            pq.append((0, j))
            p_seen.add((0, j))
        for i in range(1, m):
            pq.append((i, 0))
            p_seen.add((i, 0))
        for i in range(m):
            aq.append((i, n - 1))
            a_seen.add((i, n - 1))
        for j in range(n - 1):
            aq.append((m - 1, j))
            a_seen.add((m - 1, j))

        def get_coords(que, seen):
            coords = set()
            while que:
                i, j = que.popleft()
                coords.add((i, j))
                for i_off, j_off in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    r, c = i + i_off, j + j_off
                    if (
                        0 <= r < m
                        and 0 <= c < n
                        and heights[r][c] >= heights[i][j]
                        and (r, c) not in seen
                    ):
                        seen.add((r, c))
                        que.append((r, c))
            return coords

        p_coords = get_coords(pq, p_seen)
        a_coords = get_coords(aq, a_seen)

        return list(p_coords.intersection(a_coords))


# Time: O(M*N)

sn = Solution()
print(
    sn.pacificAtlantic(
        [
            [1, 2, 2, 3, 5],
            [3, 2, 3, 4, 4],
            [2, 4, 5, 3, 1],
            [6, 7, 1, 4, 5],
            [5, 1, 1, 2, 4],
        ]
    )
)
