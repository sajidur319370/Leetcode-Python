# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good_nodes = 0
        stk = [(root, float("-inf"))]

        while stk:
            node, largest = stk.pop()

            if largest <= node.val:
                good_nodes += 1

            largest = max(largest, node.val)

            if node.left:
                stk.append((node.left, largest))
            if node.right:
                stk.append((node.right, largest))
        return good_nodes


a = TreeNode(1)
b = TreeNode(2)
c = TreeNode(3)
d = TreeNode(4)
e = TreeNode(5)
f = TreeNode(6)
g = TreeNode(7)
a.left = b
a.right = c
b.left = d
b.right = e
c.left = f
f.left = g

sn = Solution()
print(sn.goodNodes(a))
