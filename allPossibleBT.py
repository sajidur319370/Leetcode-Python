# Definition for a binary tree node.
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def allPossibleFBT(self, n: int) -> List[Optional[TreeNode]]:
        dp = {0: [], 1: [TreeNode()]}

        def backtrack(n):
            if n in dp:
                return dp[n]
            result = []
            for l in range(n):
                r = n - l - 1
                left_tree = backtrack(l)
                right_tree = backtrack(r)
                for left_node in left_tree:
                    for right_node in right_tree:
                        result.append(TreeNode(0, left_node, right_node))
            dp[n] = result
            return result

        return backtrack(n)


s = Solution()
p = s.allPossibleFBT(7)


def dfs(root):
    if root.left:
        dfs(root.left)
    if root.right:
        dfs(root.right)
    print(root.val)


dfs(p[0])
