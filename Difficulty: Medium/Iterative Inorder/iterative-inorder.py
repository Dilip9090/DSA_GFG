# Definition for Node
# class Node:
#     def __init__(self, val):
#         self.data = val
#         self.left = None
#         self.right = None

class Solution:
    def inOrder(self, root):
        # code here
        stack = []
        stk = []
        node = root
        
        while node or stk:
            while node is not None:
                stk.append(node)
                node = node.left
            node = stk.pop()
            stack.append(node.data)
            node = node.right
        return stack    
            