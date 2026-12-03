'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def rightView(self, root):
        # code here
        ans = []
        self.find(root, 0, ans)
        return ans
        
        
        
    def find(self, node, count, ans):
        if node is None:
            return 
        
        if count == len(ans):
            ans.append(node.data)
        if node.right:
            self.find(node.right, count+1, ans)
        if node.left:
            self.find(node.left, count+1, ans)
        
        return ans