''' Binary Tree Node Structure
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None'''


class Solution:

    def maxLevel(self, root: "Node") -> int:
        """ Code Here """
        if root is None:
            return 0
            
        stack = [(root, 1)]
        height = 0

        while stack:
            node, level = stack.pop()

            height = max(height, level)

            if node.left:
                stack.append((node.left, level + 1))

            if node.right:
                stack.append((node.right, level + 1))

        return height    
        
            
        
        
        
        
        
        
        
        
        # if root is None:
        #     return 0
        
        # lh = self.maxLevel(root.left)
        # rh = self.maxLevel(root.right)
        
        # return 1 + max(lh,rh)