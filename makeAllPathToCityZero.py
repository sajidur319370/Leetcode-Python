from collections import defaultdict
from typing import List


class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:
        adjacency_list = defaultdict(list)
        directed_edges = set()
        visited = [False] * n

        for a, b in connections:
            adjacency_list[a].append(b)
            adjacency_list[b].append(a)
            directed_edges.add((a, b))

        def dfs(node):
            visited[node] = True
            count = 0
            for neighbor in adjacency_list[node]:
                if not visited[neighbor]:
                    if (neighbor, node) not in directed_edges:
                        count += 1
                    count += dfs(neighbor)
            return count

        return dfs(0)


sn = Solution()
print(sn.minReorder(6, [[0, 1], [1, 3], [2, 3], [4, 0], [4, 5]]))
