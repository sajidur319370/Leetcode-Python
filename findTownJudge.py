from collections import defaultdict
from typing import List


class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        incomingEdges = defaultdict(int)
        outgoingEdges = defaultdict(int)
        for u, v in trust:
            outgoingEdges[u] += 1
            incomingEdges[v] += 1
        for k in range(1, n + 1):
            if outgoingEdges[k] == 0 and incomingEdges[k] == n - 1:
                return k
        return -1



sn = Solution()
print(sn.findJudge(4, [[1, 3], [1, 4], [2, 3], [2, 4], [4, 3]]))
print(sn.findJudge(3, [[1, 2], [2, 3], [3, 1]]))
print(sn.findJudge(3, [[1, 3], [2, 3]]))
print(sn.findJudge(3, [[1, 2], [2, 3]]))
print(sn.findJudge(8, [[1, 2], [2, 3], [3, 4], [4, 8], [5, 2], [6, 5], [8, 7]]))
