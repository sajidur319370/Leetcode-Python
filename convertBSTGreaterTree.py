# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def convertBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        res = []
        cur_sum = 0

        def dfs(node):
            if node is None:
                return
            nonlocal cur_sum
            dfs(node.right)
            temp = node.val
            node.val += cur_sum
            cur_sum += temp
            res.append(node.val)
            dfs(node.left)

        dfs(root)
        print(res)
        return root


node1 = TreeNode(4)
node1.left = TreeNode(1)
node1.right = TreeNode(6)
node1.left.left = TreeNode(0)
node1.left.right = TreeNode(2)
node1.right.left = TreeNode(5)
node1.right.right = TreeNode(7)
node1.left.right.right = TreeNode(3)
node1.right.right.right = TreeNode(8)
sn = Solution()
print(sn.convertBST(node1))
