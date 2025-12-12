# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


from typing import Optional


class Solution:
    def mergeTrees(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> Optional[TreeNode]:
        if root1 is None:
            return root2
        if root2 is None:
            return root1
        merged_node = TreeNode(root1.val + root2.val)
        merged_node.left = self.mergeTrees(root1.left, root2.left)
        merged_node.right = self.mergeTrees(root1.right, root2.right)
        return merged_node


node1 = TreeNode(1)
node1.left = TreeNode(3)
node1.right = TreeNode(2)
node1.left.left = TreeNode(5)
# =============================
node2 = TreeNode(2)
node2.left = TreeNode(1)
node2.right = TreeNode(3)
node2.left.right = TreeNode(4)
node2.right.right = TreeNode(7)
sn = Solution()
print(sn.mergeTrees(node1, node2))
