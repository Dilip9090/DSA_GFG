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
        preorder = []
        curr = root
        
        while curr is not None:
            if curr.left is None:
                preorder.append(curr.data)
                curr = curr.right
            else:
                prev = curr.left
                
                while prev.right and prev.right != curr:
                    prev = prev.right
                if prev.right is None:
                    prev.right = curr
                    preorder.append(curr.data)
                    curr = curr.left
                else:
                    prev.right = None
                    curr = curr.right
        return preorder    
        
        
        
        
        
        
        
        
        
        
        
        # ans = []
        
        # if root is None:
        #     return ans
        
        # stk = []
        # stk.append(root)
        
        # while stk:
        #     node = stk.pop()
        #     ans.append(node.data)
            
        #     if node.right:
        #         stk.append(node.right)
        #     if node.left:
        #         stk.append(node.left)
        # return ans        