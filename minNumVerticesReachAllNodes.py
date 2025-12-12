from typing import List


class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: List[List[int]]) -> List[int]:
        dest_nodes = set()
        for src, dst in edges:
            if dst not in dest_nodes:
                dest_nodes.add(dst)
        src_nodes_only = []
        for i in range(n):
            if i not in dest_nodes:
                src_nodes_only.append(i)

        return src_nodes_only


sn = Solution()
print(sn.findSmallestSetOfVertices(n=6, edges=[[0, 1], [0, 2], [2, 5], [3, 4], [4, 2]]))
print(sn.findSmallestSetOfVertices(n=5, edges=[[0, 1], [2, 1], [3, 1], [1, 4], [2, 4]]))
