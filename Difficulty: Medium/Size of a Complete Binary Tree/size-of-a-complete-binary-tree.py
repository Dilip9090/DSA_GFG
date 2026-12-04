class Solution:

    def countNodes(self, root):
        # code here
        if root is None:
            return 0
        left = self.heightleft(root.left)
        right = self.rightheigt(root.right)
        
        if left == right:
            return ((2**(left+1))-1)
        
        else:
            return 1 + self.countNodes(root.left)+self.countNodes(root.right)
        
        
        
    def heightleft(self, node):
        height = 0
        while node:
            height += 1
            node = node.left
        return height
    
    def rightheigt(self, node):
        height = 0
        while node:
            height += 1
            node= node.right
        return height    
        
        
        
        
        
        # count = 0
        # if root is None:
        #     return count
            
        
        
        # def inorder(node,count):
        #     if node is None:
        #         return count
        #     count += 1
        #     if node.left:
        #         count = inorder(node.left, count)
        #     if node.right:
        #         count = inorder(node.right, count)
        #     return count    
        
        # return inorder(root, count)
        