from collections import defaultdict
from typing import List


class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        adj_list = defaultdict(list)
        n = len(graph)
        for i in range(n):
            adj_list[i] = graph[i]
        res = []

        def dfs(path, cur_node):
            if cur_node == n - 1:
                res.append(list(path))
            for nei in adj_list[cur_node]:
                path.append(nei)
                dfs(path, nei)
                path.pop()

        dfs([0], 0)
        return res


# Time:O(2^N*N)
# Space:(N)
sn = Solution()
print(sn.allPathsSourceTarget([[1, 2], [3], [3], []]))
print(sn.allPathsSourceTarget([[4, 3, 1], [3, 2, 4], [3], [4], []]))
