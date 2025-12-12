# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def is_same_tree(tree1, tree2):

            if tree1 is None and tree2 is None:
                return True

            if tree1 is None or tree2 is None:
                return False

            return (
                tree1.val == tree2.val
                and is_same_tree(tree1.left, tree2.left)
                and is_same_tree(tree1.right, tree2.right)
            )

        if root is None:
            return False

        return (
            is_same_tree(root, subRoot)
            or self.isSubtree(root.left, subRoot)
            or self.isSubtree(root.right, subRoot)
        )


a = TreeNode(1)
b = TreeNode(2)
c = TreeNode(3)
d = TreeNode(4)
e = TreeNode(5)
f = TreeNode(6)
g = TreeNode(7)
h = TreeNode(9)
a.left = b
a.right = c
b.left = d
b.right = e
c.left = f
f.left = g


sn = Solution()
print(sn.isSubtree(a, c))
print(sn.isSubtree(a, h))
