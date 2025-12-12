from collections import defaultdict, deque
from typing import List


class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # Assign new group IDs for ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Build dependency graphs
        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(list)
        group_indegree = [0] * m

        for curr in range(n):
            for prev in beforeItems[curr]:
                # Build item-level graph
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                # Build group-level graph
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Helper: topological sort
        def topo_sort(nodes, graph, indegree):
            queue = deque([x for x in nodes if indegree[x] == 0])
            order = []
            while queue:
                u = queue.popleft()
                order.append(u)
                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        queue.append(v)
            return order if len(order) == len(nodes) else []

        # Topological sort on groups and items
        group_order = topo_sort(list(range(m)), group_graph, group_indegree)
        item_order = topo_sort(list(range(n)), item_graph, item_indegree)

        if not group_order or not item_order:
            return []

        # Bucket items by group according to item order
        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        # Merge results following group order
        result = []
        for g in group_order:
            result.extend(grouped_items[g])
        return result


# Time:O(M+N+E)
# Space:O(M+N+E)

sn = Solution()
print(sn.sortItems(n=8, m=2, group=[-1, -1, 1, 0, 0, 1, 0, -1],
                   beforeItems=[[], [6], [5], [6], [3, 6], [], [], []]))
# output:[6,3,4,5,2,0,7,1]
print(sn.sortItems(n=8, m=2, group=[-1, -1, 1, 0, 0, 1, 0, -1], beforeItems=[[], [6], [5], [6], [3], [], [4], []]))
# output:[]
