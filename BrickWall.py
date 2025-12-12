from collections import defaultdict
from typing import List


class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        edge_count = defaultdict(int)
        for row in wall:
            position = 0
            for width in row[:-1]:
                position += width
                edge_count[position] += 1

        if not edge_count:
            return len(wall)

        max_edges = max(edge_count.values())
        return len(wall) - max_edges


# Time: O(N*L)
# Space:O(N)

sn = Solution()
print(sn.leastBricks([[1, 2, 2, 1], [3, 1, 2], [1, 3, 2], [2, 4], [3, 1, 2], [1, 3, 1, 1]]))
