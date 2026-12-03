"""
Definition of Node
class Node:
    def _init_(self,val):
        self.data = val
        self.left = None
        self.right = None
"""

class Solution:
    def paths(self, root):
        # code here
        ans = []
        if root is None:
            return ans
        temp = []    
        self.findleft(root, temp, ans)
        return ans
    
    def findleft(self, node, temp, ans):
        
        if node is None:
            return
        temp.append(node.data)
        
        if node.left is None and node.right is None:
            ans.append(temp.copy())
        if node.left:
            self.findleft(node.left, temp, ans)
        if node.right:
            self.findleft(node.right, temp, ans)
        temp.pop()
        