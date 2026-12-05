'''
Structure of a Binary Search Tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def findLCA(self, root: 'Node', n1: 'Node', n2: 'Node') -> 'Node':
        # code here
        
        if root is None:
            return None
        curr = root
        
        if curr.data < n1.data and curr.data < n2.data:
            return self.findLCA(curr.right, n1, n2)
        if curr.data > n1.data and curr.data > n2.data:
            return self.findLCA(curr.left, n1, n2)
        return root    
        
        
        
        
        
        # if root is None:
        #     return 
        # while root:
        #     if root.data == n1.data or root.data == n2.data:
        #         return root
        #     if root.data < n1.data and root.data < n2.data:
        #         root = root.right
        #     elif root.data > n1.data and root.data > n2.data:
        #         root = root.left
        #     else:
        #         return root