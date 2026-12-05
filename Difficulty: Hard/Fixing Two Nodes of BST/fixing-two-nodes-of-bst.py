''' 
Structure of a Binary Search Tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''        
class Solution:
    def correctBST(self, root: 'Node') -> 'Node':
        # code here
        self.first = None
        self.mid = None
        self.last = None
        self.prev = None
        
        self.inorder(root)
        
        if self.first and self.last:
            self.first.data, self.last.data = self.last.data, self.first.data
        elif self.first and self.mid:
            self.first.data, self.mid.data = self.mid.data, self.first.data
        return root    
    
    def inorder(self, node):
        if node is None:
            return 
        self.inorder(node.left)
        
        if self.prev is not None and node.data < self.prev.data:
            if self.first == None:
                self.first = self.prev
                self.mid = node
            else:
                self.last = node
        self.prev = node
        self.inorder(node.right)
        