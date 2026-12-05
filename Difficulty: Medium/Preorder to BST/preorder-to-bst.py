'''
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def preToBST(self, pre):
        # code here
        self.i = 0
        return self.build(pre, float('inf'))
    
    def build(self, arr, maxi):
        if self.i == len(arr) or arr[self.i] > maxi:
            return None
        root = Node(arr[self.i])        
        self.i += 1
        
        root.left = self.build(arr, root.data)
        root.right = self.build(arr, maxi)
        return root
    
    
    
    
    #     root = None
        
    #     for val in pre:
    #         root = self.maketree(root, val)
    #     return root
    
    # def maketree(self, node, val):
    #     if node is None:
    #         return Node(val)
        
    #     if node.data > val:
    #         node.left = self.maketree(node.left, val)
    #     else:
    #         node.right = self.maketree(node.right, val)
    #     return node    