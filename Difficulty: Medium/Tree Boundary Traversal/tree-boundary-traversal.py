''' Structure of a Binary Tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def boundaryTraversal(self, root):
        # code here
        res = []
        
        if root is None:
            return res
        
        if not self.isleaf(root):
            res.append(root.data)
        
        self.addleftbound(root, res)
        self.addleafes(root,res)
        self.addright(root, res)
        return res
    def addright(self, node, res):
        curr = node.right
        temp = []
        
        while curr:
            if not self.isleaf(curr):
                temp.append(curr.data)
            if curr.right:
                curr = curr.right
            else:
                curr = curr.left
        for i in range(len(temp) -1, -1, -1):
            res.append(temp[i])
            
        
        
    def addleafes(self, node, res):
        if self.isleaf(node):
            res.append(node.data)
            return
        if node.left:
            self.addleafes(node.left, res)
        if node.right:
            self.addleafes(node.right, res)
    
    def addleftbound(self, node, res):
        curr = node.left
        
        while curr:
            if not self.isleaf(curr):
                res.append(curr.data)
            
            if curr.left:
                curr = curr.left
            else:
                curr = curr.right
        
    def isleaf(self, node):
        if node.left is None and node.right is None:
            return True
            