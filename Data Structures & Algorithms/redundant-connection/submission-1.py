class Solution:

    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        par = [i for i in range(len(edges)+1)]

        def find(x):
            if x == par[x]:
                return x
            return find(par[x])

        def union(x, y):
            px = find(x)
            py = find(y)
            par[py] = px

        for x, y in edges:
            if find(x) == find(y):
                return [x, y]
            union(x, y)