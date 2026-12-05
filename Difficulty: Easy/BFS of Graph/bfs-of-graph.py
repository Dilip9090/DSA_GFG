class Solution:
    def bfs(self, adj):
        # code here
        n = len(adj)
        q = deque([0])
        visited = [0] * n
        ans = []
        visited[0] = 1
        while q:
            node = q.popleft()
            ans.append(node)
            
            for neighbour in adj[node]:
                if visited[neighbour] == 0:
                    visited[neighbour] = 1
                    q.append(neighbour)
        return ans            
        
        
        # n = len(adj)

        # visited = [False] * n
        # queue = []
        # ans = []

        # queue.append(0)
        # visited[0] = True

        # while queue:
        #     node = queue.pop(0)

        #     ans.append(node)

        #     for neighbour in adj[node]:
        #         if not visited[neighbour]:
        #             visited[neighbour] = True
        #             queue.append(neighbour)

        # return ans