""" Structure of binary tree node
class Node:
    def __init__(self, x):
        self.data = x
        self.left = None
        self.right = None
"""

class Solution:
    def buildTree(self, inorder, postorder):
        # code here
        inmap = {}
        
        for i in range(len(inorder)):
            inmap[inorder[i]] = i
        
        return self.build(inorder, 0, len(inorder)-1, postorder, 0, len(postorder)-1, inmap)    
    
    def build(self, inorder, instart, inend, postorder, poststart, postend, inmap):
        if instart > inend or poststart > postend:
            return None
        
        root = Node(postorder[postend])
        
        inroot = inmap[root.data]
        numsleft = inroot - instart
        
        root.left = self.build(
            inorder, instart, inroot-1,
            postorder, poststart, poststart+numsleft-1,
            inmap
        )

        root.right = self.build(
            inorder, inroot+1, inend,
            postorder, poststart+numsleft, postend-1,
            inmap
        )

        return root
        
        
        
        
        
        
        
        
        