from collections import defaultdict
from typing import List


# Tarjans Bridge Algorithm

class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        for u, v in connections:
            graph[u].append(v)
            graph[v].append(u)
        disc_time = [-1] * n
        low_time = [-1] * n
        timer = [0]
        res = []

        def dfs(u, parent):
            disc_time[u] = timer[0]
            low_time[u] = timer[0]
            timer[0] += 1
            for v in graph[u]:
                if v != parent:
                    if disc_time[v] == -1:
                        dfs(v, u)
                        low_time[u] = min(low_time[u], low_time[v])
                        if low_time[v] > disc_time[u]:
                            res.append([u, v])
                    else:
                        low_time[u] = min(low_time[u], disc_time[v])

        dfs(0, -1)
        return res


# Time:O(M+N)
# Space:O(M+N)

sn = Solution()
print(sn.criticalConnections(n=4, connections=[[0, 1], [1, 2], [2, 0], [1, 3]]))
