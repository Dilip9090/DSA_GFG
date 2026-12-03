'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def bottomView(self, root):
        # code here
        ans = []
        
        if root is None:
            return ans
        
        mpp = {}
        q = deque([(root, 0)])
        
        while q:
            node, x = q.popleft()
            
            mpp[x] = node.data
            
            if node.left:
                q.append((node.left, x-1))
            if node.right:
                q.append((node.right, x+1))
        for i in sorted(mpp):
            ans.append(mpp[i])
        return ans    