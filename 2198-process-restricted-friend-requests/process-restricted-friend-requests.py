
class Solution:
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX == rootY:
                return

            if rank[rootX] < rank[rootY]:
                rootX, rootY = rootY, rootX

            parent[rootY] = rootX

            if rank[rootX] == rank[rootY]:
                rank[rootX] += 1

        result = []

        for u, v in requests:
            rootU = find(u)
            rootV = find(v)

            if rootU == rootV:
                result.append(True)
                continue

            allowed = True

            for x, y in restrictions:
                rootX = find(x)
                rootY = find(y)

                if ((rootX == rootU and rootY == rootV) or
                    (rootX == rootV and rootY == rootU)):
                    allowed = False
                    break

            if allowed:
                union(rootU, rootV)
                result.append(True)
            else:
                result.append(False)

        return result
