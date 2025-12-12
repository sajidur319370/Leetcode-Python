from collections import defaultdict, deque
from typing import List


class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:

        adjacency_list = defaultdict(list)
        for i, eq in enumerate(equations):
            u, v = eq
            adjacency_list[u].append([v, values[i]])
            adjacency_list[v].append([u, 1 / values[i]])

        def bfs(src, dest):
            if src not in adjacency_list or dest not in adjacency_list:
                return -1
            q = deque()
            visited = set()
            q.append([src, 1])
            visited.add(src)
            while q:
                node, weight = q.popleft()
                if node == dest:
                    return weight
                for neighbor, edge_weight in adjacency_list[node]:
                    if neighbor not in visited:
                        q.append([neighbor, weight * edge_weight])
                        visited.add(neighbor)
            return -1

        res = []
        for u, v in queries:
            res.append(bfs(u, v))
        return res


# Time:O(Q*N)
# Space:O(N)

sn = Solution()
print(sn.calcEquation(equations=[["a", "b"], ["b", "c"]], values=[2.0, 3.0],
                      queries=[["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]]))
print(sn.calcEquation(equations=[["a", "b"], ["b", "c"], ["bc", "cd"]], values=[1.5, 2.5, 5.0],
                      queries=[["a", "c"], ["c", "b"], ["bc", "cd"], ["cd", "bc"]]))
print(sn.calcEquation(equations=[["a", "b"]], values=[0.5], queries=[["a", "b"], ["b", "a"], ["a", "c"], ["x", "y"]]))
