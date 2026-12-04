""" Binary Tree Node Structure
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
"""
class Solution:
    def flatten(self, root):
        #code here
        curr = root

        while curr is not None:
            if curr.left is not None:
                prev = curr.left

                while prev.right:
                    prev = prev.right

                prev.right = curr.right
                curr.right = curr.left
                curr.left = None

            curr = curr.right
        
        
        
        
        
        
        
        # if root is None:
        #     return

        # st = []
        # st.append(root)

        # while st:
        #     curr = st.pop()

        #     if curr.right:
        #         st.append(curr.right)

        #     if curr.left:
        #         st.append(curr.left)

        #     if st:
        #         curr.right = st[-1]

        #     curr.left = None
        
        
        
        
        
        
        
        
        
    #     self.prev = None
    #     self.solve(root)

    # def solve(self, node):
    #     if node is None:
    #         return 
        
    #     self.solve(node.right)
    #     self.solve(node.left)
        
    #     node.right = self.prev
    #     node.left = None
    #     self.prev = node