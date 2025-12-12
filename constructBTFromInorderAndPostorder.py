from typing import Optional, List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        inorder_map = {v: i for i, v in enumerate(inorder)}

        def build(l, r):
            if l > r:
                return None
            root = TreeNode(postorder.pop())
            idx = inorder_map[root.val]
            root.right = build(idx + 1, r)
            root.left = build(l, idx - 1)
            return root

        return build(0, len(inorder) - 1)


# Time:O(N)
# Space:O(N)

sn = Solution()
print(sn.buildTree(inorder=[9, 3, 15, 20, 7], postorder=[9, 15, 7, 20, 3]))
