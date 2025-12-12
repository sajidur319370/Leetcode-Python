# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def evaluateTree(self, root: Optional[TreeNode]) -> bool:
        if not root.left and not root.right:
            return root.val == 1
        if root.val == 2:
            return self.evaluateTree(root.left) or self.evaluateTree(root.right)
        if root.val == 3:
            return self.evaluateTree(root.left) and self.evaluateTree(root.right)


a = TreeNode(3)
b = TreeNode(3)
c = TreeNode(2)
d = TreeNode(0)
e = TreeNode(0)
f = TreeNode(3)
g = TreeNode(2)
h = TreeNode(1)
i = TreeNode(3)
j = TreeNode(1)
k = TreeNode(1)
l = TreeNode(2)
m = TreeNode(1)
n = TreeNode(1)

# Level-order connections
a.left = b
a.right = c

b.left = d
b.right = e

c.left = f
c.right = g

f.left = h
f.right = i

g.left = j
g.right = k

i.left = l
i.right = m

sn = Solution()
print(sn.evaluateTree(a))
print(sn.evaluateTree(l))
