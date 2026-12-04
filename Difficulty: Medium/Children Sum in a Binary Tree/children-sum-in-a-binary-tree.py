'''
# Node Class:
class Node:
    def init(self,val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def isSumProperty(self, root):
        # code here
        if root is None:
            return 0
        total = 0
        if root.left:
            total += root.left.data
        if root.right:
            total += root.right.data
        if root.left or root.right:
            if total != root.data:
                return False
        if root.left:
            if self.isSumProperty(root.left) == False:
                return False
        if root.right:
            if self.isSumProperty(root.right) == False:
                return False
        return True    