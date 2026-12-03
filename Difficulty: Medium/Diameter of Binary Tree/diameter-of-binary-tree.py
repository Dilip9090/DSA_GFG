''' Structure of binary tree Node 
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def diameter(self, root):
        # code here
        ans = [0]
        self.findlen(root, ans)
        return ans[0]

    def findlen(self, node, ans):
        if node is None:
            return 0
    
        lh = self.findlen(node.left, ans)
        rh = self.findlen(node.right, ans)
    
        ans[0] = max(ans[0], lh + rh)
    
        return 1 + max(lh, rh)