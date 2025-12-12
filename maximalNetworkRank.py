from collections import defaultdict
from itertools import combinations
from typing import List


class Solution:
    def maximalNetworkRank(self, n: int, roads: List[List[int]]) -> int:
        graph = defaultdict(set)
        for src, dst in roads:
            graph[src].add(dst)
            graph[dst].add(src)
        res = 0
        for src, dst in combinations(graph.keys(), 2):
            is_connected = 1 if src in graph[dst] else 0
            src_connections = len(graph[src])
            dst_connections = len(graph[dst])
            res = max(res, src_connections + dst_connections - is_connected)
        return res


# Time:O(N*N)
# Space:O(N*N)
sn = Solution()
print(sn.maximalNetworkRank(4, [[0, 1], [0, 3], [1, 2], [1, 3]]))
print(sn.maximalNetworkRank(4, [[0, 1], [0, 3], [1, 2], [1, 3], [2, 3], [2, 4]]))
print(sn.maximalNetworkRank(8, [[0, 1], [1, 2], [2, 3], [2, 4], [5, 6], [5, 7]]))
