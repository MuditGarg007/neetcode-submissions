class Solution:
    def dfs(self, adj, vis, node):
        if vis[node]:
            return
        vis[node] = True

        for nbr in adj[node]:
            if not vis[nbr]:
                self.dfs(adj, vis, nbr)
        

    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        vis = [False] * n
        count = 0
        for node in range(n):
            if vis[node]:
                continue
            self.dfs(adj, vis, node)
            count +=1

        return count