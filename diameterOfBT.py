# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diameter = [0]

        def height(root):
            if not root:
                return 0

            leftHeight = height(root.left)
            rightHeight = height(root.right)

            max_diameter[0] = max(max_diameter[0], leftHeight + rightHeight)
            return 1 + max(leftHeight, rightHeight)

        height(root)
        return max_diameter[0]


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
print(sn.diameterOfBinaryTree(a))
