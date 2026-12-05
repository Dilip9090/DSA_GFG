class Solution:
    def dfs(self, adj):
        # code here
        n = len(adj)
        arr = []
        visited = [False] * n
        
        start = 0
        self.dfs2(start, adj, arr, visited)
        return arr
        
    def dfs2(self, node, adj, arr, visited):
        visited[node] = True
        arr.append(node)
        
        for i in adj[node]:
            if visited[i] == False:
                self.dfs2(i, adj, arr, visited)