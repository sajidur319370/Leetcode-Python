from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.root = root
        self.stk = []
        cur = self.root
        while cur:
            self.stk.append(cur)
            cur = cur.left

    def next(self) -> int:
        res = self.stk.pop()
        cur = res.right
        while cur:
            self.stk.append(cur)
            cur = cur.left
        return res.val

    def hasNext(self) -> bool:
        return self.stk != []


node = TreeNode(7)
node.left = TreeNode(3)
node.right = TreeNode(15)
node.right.left = TreeNode(9)
node.right.right = TreeNode(20)

it = BSTIterator(node)
print(it.hasNext())
print(it.next())
print(it.next())
print(it.next())
print(it.next())
print(it.hasNext())
print(it.next())
print(it.hasNext())
