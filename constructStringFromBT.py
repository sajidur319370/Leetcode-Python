from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def tree2str(self, root: Optional[TreeNode]) -> str:
        res = []

        def dfs(node):
            if not node:
                return ""
            res.append("(")
            res.append(str(node.val))
            if node.right and not node.left:
                res.append("()")
            if node.left:
                dfs(node.left)
            if node.right:
                dfs(node.right)
            res.append(")")

        dfs(root)
        print(res)
        return "".join(res)[1:-1]


nod1 = TreeNode(7)
nod1.left = TreeNode(3)
nod1.right = TreeNode(15)
# nod1.right.left = TreeNode(9)
nod1.right.right = TreeNode(20)
# ====================================
nod2 = TreeNode(1)
nod2.left = TreeNode(2)
nod2.right = TreeNode(3)
nod2.left.left = TreeNode(4)
# ====================================
nod3 = TreeNode(1)
nod3.left = TreeNode(2)
nod3.right = TreeNode(3)
# nod3.left.left = TreeNode(4)
nod3.left.right = TreeNode(5)

sn = Solution()
print(sn.tree2str(nod1))
print(sn.tree2str(nod2))
print(sn.tree2str(nod3))
