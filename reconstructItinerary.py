import heapq
from collections import defaultdict
from typing import List


class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adjList = defaultdict(list)
        for src, dst in tickets:
            heapq.heappush(adjList[src], dst)

        path = []

        def dfs(src):
            while adjList[src]:
                dst = heapq.heappop(adjList[src])
                dfs(dst)
            path.append(src)

        dfs('JFK')
        return path[::-1]


sn = Solution()
print(sn.findItinerary([["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]]))
