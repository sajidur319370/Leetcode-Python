# Definition for a binary tree node.
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def findBottomLeftValue(self, root: Optional[TreeNode]) -> int:
        if not root:
            return []
        q = deque([root])
        res = []
        while q:
            level = []

            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(level)
        print(res)
        return res[-1][0]


sn = Solution()
node = TreeNode(1)
node.left = TreeNode(2)
node.right = TreeNode(3)
node.left.left = TreeNode(4)
node.right.left = TreeNode(5)
node.right.right = TreeNode(6)
node.right.left.left = TreeNode(7)
node.right.left.left.right = TreeNode(8)
print(sn.findBottomLeftValue(node))
