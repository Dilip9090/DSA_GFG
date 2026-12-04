'''
# Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def maxWidth(self, root):
        #code here
        ans = 0
        if root is None:
            return ans
        
        q = deque([root])
        
        while q:
            size = len(q)
            ans = max(ans, size)
            
            for i in range(size):
                node = q.popleft()
                
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return ans            