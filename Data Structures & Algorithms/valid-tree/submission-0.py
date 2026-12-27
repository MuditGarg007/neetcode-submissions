class Solution:
    def dfs(self, adj, vis, node, par):
        if vis[node]:
            return False
        
        vis[node] = True

        for nbr in adj[node]:
            if nbr == par:
                continue
            if vis[nbr]:
                return False
            if not self.dfs(adj, vis, nbr, node):
                return False
    
        return True
    
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = defaultdict(list)

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        vis = [False] * n

        if self.dfs(adj, vis, 0, None) and False not in vis:
            return True
        return False