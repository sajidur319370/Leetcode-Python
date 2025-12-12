from collections import defaultdict, deque
from typing import List


class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: List[List[int]], blueEdges: List[List[int]]) -> List[int]:
        blue = defaultdict(list)
        red = defaultdict(list)
        for src, dst in redEdges:
            red[src].append(dst)
        for src, dst in blueEdges:
            blue[src].append(dst)

        q = deque()
        q.append([0, 0, None])  # node, length, edge_color
        visit = set()
        answer = [-1] * n
        while q:
            node, length, edge_color = q.popleft()
            if answer[node] == -1:
                answer[node] = length
            if edge_color != "RED":
                for nei in red[node]:
                    if (nei, "RED") not in visit:
                        visit.add((nei, "RED"))
                        q.append([nei, length + 1, "RED"])
            if edge_color != "BLUE":
                for nei in blue[node]:
                    if (nei, "BLUE") not in visit:
                        visit.add((nei, "BLUE"))
                        q.append([nei, length + 1, "BLUE"])
        return answer


sn = Solution()
print(sn.shortestAlternatingPaths(n=3, redEdges=[[0, 1], [1, 2]], blueEdges=[]))
print(sn.shortestAlternatingPaths(n=3, redEdges=[[0, 1]], blueEdges=[[1, 2]]))
print(sn.shortestAlternatingPaths(n=4, redEdges=[[0, 1], [1, 3], [2, 3]], blueEdges=[[0, 2], [1, 2]]))
