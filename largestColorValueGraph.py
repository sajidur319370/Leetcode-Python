from collections import defaultdict
from typing import List


class Solution:
    def largestPathValue(self, colors: str, edges: List[List[int]]) -> int:
        adjacency_list = defaultdict(list)
        for src, dst in edges:
            adjacency_list[src].append(dst)

        def dfs(node):
            if node in path:
                return float("inf")
            if node in visited:
                return 0
            visited.add(node)
            path.add(node)
            color_index = ord(colors[node]) - ord('a')
            color_count[node][color_index] = 1
            for nei in adjacency_list[node]:
                if dfs(nei) == float('inf'):
                    return float('inf')
                for c in range(26):
                    color_count[node][c] = \
                        max(color_count[node][c],
                            (1 if c is color_index else 0) + \
                            color_count[nei][c])
            path.remove(node)
            return max(color_count[node])

        n = len(colors)
        visited = set()
        path = set()
        res = 0
        color_count = [[0] * 26 for _ in range(n)]

        for i in range(n):
            res = max(dfs(i), res)

        return -1 if res == float('inf') else res


sn = Solution()
print(sn.largestPathValue(colors="abaca", edges=[[0, 1], [0, 2], [2, 3], [3, 4]]))
print(sn.largestPathValue(colors="a", edges=[[0, 0]]))
