class Solution:
    def numTrees(self, n: int) -> int:
        num_of_trees = [0] * (n + 1)
        num_of_trees[0] = 1
        for nodes in range(1, n + 1):
            for root in range(nodes):
                num_of_trees[nodes] += (
                    num_of_trees[root] * num_of_trees[nodes - root - 1]
                )
        return num_of_trees[-1]


# 1 ,2, 3
# Tree like this : n = 3    output = 5
#    2          1         2          3       3
#  /   \         \       /          /       /
# 1      3        2     1          2       1
#                  \     \        /         \
#                   3     3      1           2


s = Solution()
print(s.numTrees(3))
