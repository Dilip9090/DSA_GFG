'''
Structure of a Binary Search Tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def insert(self, root: 'Node', key: int) -> 'Node':
        # code here
        
        if root is None:
            return Node(key)
            
        if root.data == key:
            return root
        elif root.data > key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)
        return root    