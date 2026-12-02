''' Binary Tree Node Structure
class Node:
    def init(self,val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def postOrder(self,root):
        # code here
        stack1 = []
        stack2 = []
        ans = []
        
        if root is None:
            return ans
        stack1.append(root)
        
        while stack1:
            root = stack1.pop()
            stack2.append(root.data)
            if root.left:
                stack1.append(root.left)
            if root.right:
                stack1.append(root.right)
        
        while stack2:
            ans.append(stack2.pop())
        return ans    