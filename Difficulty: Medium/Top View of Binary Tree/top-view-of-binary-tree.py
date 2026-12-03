'''
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def topView(self, root):
        # code here
        ans = []
        
        if root is None:
            return ans
        
        mpp = {}
        q = deque([(root, 0)])
        
        while q:
            node, x = q.popleft()
            
            if x not in mpp:
                mpp[x] = node.data
            
            if node.left:
                q.append((node.left, x-1))
            if node.right:
                q.append((node.right, x+1))
        
        for i in sorted(mpp):
            ans.append(mpp[i])
        return ans    