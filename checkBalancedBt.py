# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = [True]

        def height(root):
            if not root:
                return 0

            leftHeight = height(root.left)

            if balanced[0] is False:
                return False

            rightHeight = height(root.right)

            if abs(leftHeight - rightHeight) > 1:
                balanced[0] = False
                return 0
            return 1 + max(leftHeight, rightHeight)

        height(root)
        return balanced[0]


a = TreeNode(1)
b = TreeNode(2)
c = TreeNode(3)
d = TreeNode(4)
e = TreeNode(5)
f = TreeNode(6)
g = TreeNode(7)
a.left = b
a.right = c
b.left = d
b.right = e
c.left = f
f.left = g

sn = Solution()
print(sn.isBalanced(c))
