class Solution:

    def dfs(self, i, adj, vis, res):
        if vis[i] == 1:
            return False
        if vis[i] == 2:
            return True
        
        vis[i] = 1

        for nbr in adj[i]:
            if vis[nbr] == 1:
                return False
            if vis[nbr] == 0 and not self.dfs(nbr, adj, vis, res):
                return False
        
        vis[i] = 2
        res.append(i)
        return True

    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)

        for a, b in prerequisites:
            adj[a].append(b)

        vis = [0] * numCourses
        res = []
        for i in range(numCourses):
            if vis[i] == 0 and not self.dfs(i, adj, vis, res):
                return []
        return res
            