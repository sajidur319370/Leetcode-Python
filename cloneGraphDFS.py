# Definition for a Node.
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


from typing import DefaultDict, Optional


class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:

        def dfs(node):
            if node is None:
                return None
            if node in g:
                return g[node]
            cloned = Node(node.val)
            g[node] = cloned
            for neighbour in node.neighbors:
                cloned.neighbors.append(dfs(neighbour))
            return cloned

        g = DefaultDict()
        return dfs(node)


s = Solution()

one = Node(1)
two = Node(2)
four = Node(4)
three = Node(3)
one.neighbors = [two, four]
two.neighbors = [one, three]
three.neighbors = [two, four]
four.neighbors = [one, three]


print(s.cloneGraph(two).val)
