class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets.sort(reverse = True)

        adj = defaultdict(list)

        for t in tickets:
            adj[t[0]].append(t[1])

        res = []
        def dfs(src):
            while adj[src]:
                dest = adj[src].pop()
                dfs(dest)
            res.append(src)
        dfs("JFK")
        return res[::-1]