from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        if not root:
            return 0
        root_path_sum = self.pathSumRoot(root, targetSum)
        left_path_sum = self.pathSum(root.left, targetSum)
        right_path_sum = self.pathSum(root.right, targetSum)
        return root_path_sum + left_path_sum + right_path_sum

    def pathSumRoot(self, root: Optional[TreeNode], targetSum: int):
        res = 0
        if not root:
            return 0
        stk = [(root, root.val)]
        while stk:
            node, total = stk.pop()
            if total == targetSum:
                res += 1
            if node.left:
                stk.append((node.left, total + node.left.val))
            if node.right:
                stk.append((node.right, total + node.right.val))
        return res


# root
root = TreeNode(10)

# level 1
root.left = TreeNode(5)
root.right = TreeNode(-3)

# level 2
root.left.left = TreeNode(3)
root.left.right = TreeNode(2)
root.right.right = TreeNode(11)

# level 3
root.left.left.left = TreeNode(3)
root.left.left.right = TreeNode(-2)
root.left.right.right = TreeNode(1)

sn = Solution()
print(sn.pathSum(root, 8))
