''' Structure of Binary Tree Node 
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def kdistance(self, root, k):
        # code here
        ans = []
        
        if root is None:
            return ans
        
        q = deque([root])
        depth = 0
        
        while q:
            size = len(q)
            
            if depth == k:
                for i in range(size):
                    node = q.popleft()
                    ans.append(node.data)
                return ans
            
            for i in range(size):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            depth += 1
        return ans    