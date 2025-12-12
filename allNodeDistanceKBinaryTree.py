from collections import deque, defaultdict
from typing import List


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        if not target:
            return [target.val]

        graph = defaultdict(list)
        q = deque([root])
        while q:
            node = q.popleft()
            if node.left:
                q.append(node.left)
                graph[node].append(node.left)
                graph[node.left].append(node)
            if node.right:
                q.append(node.right)
                graph[node].append(node.right)
                graph[node.right].append(node)
        res = []
        visit = {target}
        q = deque([(target, 0)])
        while q:
            node, length = q.popleft()
            if length == k:
                res.append(node.val)
            else:
                for nei in graph[node]:
                    if nei not in visit:
                        visit.add(nei)
                        q.append((nei, length + 1))
        return res


# Time:O(N)
# Space:O(N)
root = TreeNode(3)
root.left = TreeNode(5)
root.right = TreeNode(1)
root.left.left = TreeNode(6)
root.left.right = TreeNode(2)
root.right.left = TreeNode(0)
root.right.right = TreeNode(8)
root.left.right.left = TreeNode(7)
root.left.right.right = TreeNode(4)

sn = Solution()
print(sn.distanceK(root, root.left, 2))
