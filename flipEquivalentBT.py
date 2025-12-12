# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def flipEquiv(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        if not root1 and not root2:
            return True
        if not root1 or not root2:
            return False
        if root1.val != root2.val:
            return False
        return (self.flipEquiv(root1.left, root2.left)
                and self.flipEquiv(root1.right, root2.right)) \
            or (self.flipEquiv(root1.left, root2.right)
                and self.flipEquiv(root1.right, root2.left))


node1 = TreeNode(1)
node1.left = TreeNode(2)
node1.right = TreeNode(3)
node1.right.left = TreeNode(6)
node1.left.left = TreeNode(4)
node1.left.right = TreeNode(5)
node1.left.right.left = TreeNode(7)
node1.left.right.right = TreeNode(8)
# ======================================
node2 = TreeNode(1)
node2.left = TreeNode(3)
node2.right = TreeNode(2)
node2.left.right = TreeNode(6)
node2.right.left = TreeNode(4)
node2.right.right = TreeNode(5)
node2.right.right.left = TreeNode(8)
node2.right.right.right = TreeNode(7)

sn = Solution()
print(sn.flipEquiv(node1, node2))
