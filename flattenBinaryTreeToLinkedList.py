from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """

        def dfs(node):
            if not node:
                return None
            left_tail = dfs(node.left)
            right_tail = dfs(node.right)
            if node.left:
                left_tail.right = node.right
                node.right = node.left
                node.left = None
            last = right_tail or left_tail or node
            return last

        dfs(root)
        return root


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
print(sn.flatten(node))
