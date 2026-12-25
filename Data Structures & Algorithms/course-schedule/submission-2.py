class Solution:
    def dfs(self,i, adj, vis):
        if vis[i] == 1:
            return False
        if vis[i] == 2:
            return True

        vis[i] = 1

        for nbr in adj[i]:
            if vis[nbr] == 1:
                return False
            if vis[nbr] == 0 and not self.dfs(nbr, adj, vis):
                return False

        vis[i] = 2
        return True
                

    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)

        for a, b in prerequisites:
            adj[a].append(b)

        vis = [0] * numCourses

        for i in range(numCourses):
            if vis[i] == 0:
                if not self.dfs(i,adj, vis):
                    return False

        return True
        