from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        # Give every ungrouped item its own unique group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        # Build graphs
        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree):
            q = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        q.append(nei)

            if len(result) != len(indegree):
                return []

            return result

        # Sort groups
        sorted_groups = topo_sort(group_graph, group_indegree)

        if not sorted_groups:
            return []

        # Sort items
        sorted_items = topo_sort(item_graph, item_indegree)

        if len(sorted_items) != n:
            return []

        # Collect items by group
        group_items = [[] for _ in range(m)]

        for item in sorted_items:
            group_items[group[item]].append(item)

        # Combine groups in sorted order
        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer