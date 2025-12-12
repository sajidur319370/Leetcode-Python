from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:

        def dfs(root):
            if not root:
                return [0, 0]
            leftSub = dfs(root.left)
            rightSub = dfs(root.right)
            withRoot = root.val + leftSub[1] + rightSub[1]
            withoutRoot = max(leftSub) + max(rightSub)
            return [withRoot, withoutRoot]

        return max(dfs(root))


s = Solution()
tree = TreeNode(3)
tree.left = TreeNode(4)
tree.right = TreeNode(5)
tree.left.left = TreeNode(1)
tree.left.right = TreeNode(3)
tree.right.right = TreeNode(1)
print(s.rob(tree))
