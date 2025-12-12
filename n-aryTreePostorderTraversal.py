from typing import Optional, List


# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children


class Solution:
    def postorder(self, root: 'Node') -> List[int]:
        arr = []

        def helper(node):
            if node is None:
                return arr
            if node.children is None:
                arr.append(node.val)
                return arr
            for child in node.children:
                helper(child)
            arr.append(node.val)
            return arr

        return helper(root)


"""
1
├── 2
├── 3
│   ├── 6
│   └── 7
│       └── 11
│           └── 14
├── 4
│   └── 8
│       └── 12
└── 5
    ├── 9
    │   └── 13
    └── 10
"""

# Leaf nodes
node14 = Node(14)
node12 = Node(12)
node13 = Node(13)

# Level 3
node11 = Node(11, [node14])
node8 = Node(8, [node12])
node9 = Node(9, [node13])
node10 = Node(10)

# Level 2
node6 = Node(6)
node7 = Node(7, [node11])
node3 = Node(3, [node6, node7])
node4 = Node(4, [node8])
node5 = Node(5, [node9, node10])

# Level 1 (root)
node2 = Node(2)
root = Node(1, [node2, node3, node4, node5])
sn = Solution()
print(sn.postorder(root))
print(sn.postorder(node14))
print(sn.postorder(None))
