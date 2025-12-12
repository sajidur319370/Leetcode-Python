# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        def dfs(node, num):
            if not node:
                return 0
            num = 10 * num + node.val
            if not node.left and not node.right:
                return num

            return dfs(node.left, num) + dfs(node.right, num)

        return dfs(root, 0)


node = TreeNode(2)
node.left = TreeNode(1)
node.right = TreeNode(3)
node.left.right = TreeNode(4)
node.right.right = TreeNode(7)

sn = Solution()
print(sn.sumNumbers(node))
