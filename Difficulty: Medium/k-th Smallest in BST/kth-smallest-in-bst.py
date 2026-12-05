'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def kthSmallest(self, root, k): 
        # code here
        arr = []
        self.findkth(root, arr)
        if len(arr) < k:
            return -1
        return arr[k-1]
    
    def findkth(self, node, arr):
        if node is None:
            return arr
        self.findkth(node.left, arr)
        arr.append(node.data)
        self.findkth(node.right, arr)
    
        
    #     arr = self.findseen(root)
    #     arr.sort()
    #     return arr[k-1]
        
    
    # def findseen(self, node):
    #     seen = []
        
    #     if node is None:
    #         return seen
    #     q = deque([node])
    #     while q:
    #         curr = q.popleft()
    #         seen.append(curr.data)
            
    #         if curr.right:
    #             q.append(curr.right)
    #         if curr.left:
    #             q.append(curr.left)
    #     return seen        