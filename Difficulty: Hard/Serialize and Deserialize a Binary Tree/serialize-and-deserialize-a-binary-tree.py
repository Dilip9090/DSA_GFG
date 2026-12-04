''' Structure of binary tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def serialize(self, root):
        #code here
        arr = []
        
        if root is None:
            return arr
        
        q = deque([root])
        
        while q:
            node = q.popleft()
            if node is None:
                arr.append('N')
                continue
            arr.append(node.data)
            q.append(node.left)
            q.append(node.right)
        return arr    
    def deSerialize(self, arr):
        #code here
        if not arr:
            return None
        if arr[0] == 'N':
            return None
        
        root = Node(arr[0])
        q = deque([root])
        i = 1
        
        while q and i < len(arr):
            node = q.popleft()
            
            if arr[i] != 'N':
                node.left = Node(arr[i])
                q.append(node.left)
            i += 1
            
            if i < len(arr) and arr[i] != 'N':
                node.right = Node(arr[i])
                q.append(node.right)
            i += 1 
        return root    
                