''' Structure of binary tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def isSymmetric(self, root):
        # code here
        if root is None:
            return False
        
        ans = self.issymmetric(root.left, root.right)
        return ans
    
    def issymmetric(self, left, right):
        if left is None and right is None:
            return True
        if left is None or right is None:
            return False
        if left.data != right.data:
            return False
        return self.issymmetric(left.left, right.right) and self.issymmetric(left.right, right.left)    