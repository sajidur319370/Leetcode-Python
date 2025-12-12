from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def longestZigZag(self, root: Optional[TreeNode]) -> int:
        res = [0]

        def dfs(node: Optional[TreeNode], direction: str, length):
            if not node:
                return
            res[0] = max(res[0], length)
            if direction == "left":
                dfs(node.right, "right", length + 1)
                dfs(node.left, "left", 1)
            else:
                dfs(node.left, "left", length + 1)
                dfs(node.right, "right", 1)

        dfs(root.left, "left", 1)
        dfs(root.right, "right", 1)
        return res[0]


# Time complexity: O(N)
# Space complexity: O(H)

# Root
n = TreeNode(1)
# level 1
n.right = TreeNode(1)
# level 2
n.right.left = TreeNode(1)
n.right.right = TreeNode(1)
# level 3
n.right.right.left = TreeNode(1)
n.right.right.right = TreeNode(1)
# level 4
n.right.right.left.right = TreeNode(1)
# level 5
n.right.right.left.right.right = TreeNode(1)
# ========================================================================
root = TreeNode(1)
# level 1
root.left = TreeNode(1)
root.right = TreeNode(1)
# level 2
root.left.left = None
root.left.right = TreeNode(1)
root.right.left = None
root.right.right = None
# level 3
root.left.right.left = TreeNode(1)
root.left.right.right = TreeNode(1)
# level 4
root.left.right.left.left = None
root.left.right.left.right = TreeNode(1)
root.left.right.right.left = None
root.left.right.right.right = None

sn = Solution()
print(sn.longestZigZag(n))
print(sn.longestZigZag(root))
