from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:

        def leaf_traversal(root):
            leaves = []

            def dfs(node):
                if not node:
                    return

                if not node.left and not node.right:
                    leaves.append(node.val)
                dfs(node.left)
                dfs(node.right)

            dfs(root)
            return leaves

        return leaf_traversal(root1) == leaf_traversal(root2)


a = TreeNode(10)
b = TreeNode(5)
c = TreeNode(15)
d = TreeNode(3)
e = TreeNode(7)
f = TreeNode(13)
g = TreeNode(18)
h = TreeNode(1)
i = TreeNode(6)

a.left = b
a.right = c
b.left = d
b.right = e
c.left = f
c.right = g
d.left = h
e.left = i

sn = Solution()
print(sn.leafSimilar(a, b))
