# Definition for a binary tree node.


class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Codec:

    def __init__(self):
        self.i = 0

    def serialize(self, root):
        """
        Encodes a tree to a single string.
        :type root: TreeNode
        :rtype: str
        """
        data_arr = []

        def dfs(node):
            if not node:
                data_arr.append("N")
                return
            data_arr.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(data_arr)

    def deserialize(self, data):
        """
        Decodes your encoded data to tree.
        :type data: str
        :rtype: TreeNode
        """

        data_arr = data.split(",")
        print(data_arr)
        self.i = 0

        def dfs():
            if data_arr[self.i] == "N":
                self.i += 1
                return None
            node = TreeNode(int(data_arr[self.i]))
            self.i += 1
            node.left = dfs()
            node.right = dfs()

            return node

        return dfs()


node = TreeNode(1)
node.left = TreeNode(2)
node.right = TreeNode(3)
node.right.left = TreeNode(4)
node.right.right = TreeNode(5)
cd = Codec()
print(cd.serialize(node))
print(cd.deserialize(cd.serialize(node)))
