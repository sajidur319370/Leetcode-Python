from collections import deque
from typing import Optional, List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque([root] if root else [])
        res = []
        while q:
            level = []
            for i in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            if len(res) % 2 == 1:
                res.append(level[::-1])
            else:
                res.append(level)

        return res


# Time: O(N)
# Space:O(N)

# root
root = TreeNode(3)

# level 1
root.left = TreeNode(9)
root.right = TreeNode(20)

# level 2
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

sn = Solution()
print(sn.zigzagLevelOrder(root))
