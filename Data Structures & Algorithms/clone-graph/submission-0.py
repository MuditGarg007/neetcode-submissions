"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def dfs(self, node, visited):
        newNode = Node(node.val, [])
        visited[newNode.val] = newNode
        for nbr in node.neighbors:
            if nbr.val in visited:
                newNode.neighbors.append(visited[nbr.val])
            else:
                newNbr = self.dfs(nbr, visited)
                newNode.neighbors.append(newNbr)
        return newNode
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        return self.dfs(node, {})

        

        