'''Structure of Tree Node
class Node:
    def __init__(self,val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def preOrder(self, root):
    # code here
        stack = []
        
        if root is None:
            return stack
            
        
        stk = []
        stk.append(root)
        
        while stk:
            node = stk.pop()
            stack.append(node.data)
            
            if node.right:
                stk.append(node.right)
            if node.left:
                stk.append(node.left)
        return stack        