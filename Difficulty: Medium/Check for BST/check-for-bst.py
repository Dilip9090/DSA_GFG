'''
Structure of a Binary Search Tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def isBST(self, root: 'Node') -> bool:
        #code here
        return self.isvalidbst(root, float('-inf'), float('inf'))
    
    def isvalidbst(self, node, mini, maxi):
        if node is None:
            return True
        if node.data >= maxi or node.data <= mini:
            return False
        return self.isvalidbst(node.left, mini, node.data) and self.isvalidbst(node.right, node.data, maxi)