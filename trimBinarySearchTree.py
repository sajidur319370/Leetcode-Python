from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def trimBST(self, root: Optional[TreeNode], low: int, high: int) -> Optional[TreeNode]:
        def trim(node, low, high):
            if not node:
                return None
            if node.val < low:
                return trim(node.right, low, high)
            if node.val > high:
                return trim(node.left, low, high)
            node.left = trim(node.left, low, high)
            node.right = trim(node.right, low, high)
            return node

        return trim(root, low, high)


node = TreeNode(7)
node.left = TreeNode(3)
node.right = TreeNode(10)
node.left.left = TreeNode(1)
node.left.right = TreeNode(4)
node.right.left = TreeNode(8)
node.right.right = TreeNode(13)
node.left.left.left = TreeNode(0)
node.left.left.right = TreeNode(2)
node.left.right.left = TreeNode(5)
node.left.right.right = TreeNode(6)
node.right.left.right = TreeNode(9)

sn = Solution()
print(sn.trimBST(node, 3, 10))
