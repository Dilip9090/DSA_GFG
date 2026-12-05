"""
Structure of a Binary Search Tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
"""        
class Solution:
    def delNode(self, root: 'Node', x: int) -> 'Node':
        # code here
        if root is None:
            return None

        if root.data == x:
            return self.helper(root)

        dummy = root

        while root is not None:

            if root.data > x:
                if root.left and root.left.data == x:
                    root.left = self.helper(root.left)
                    break
                else:
                    root = root.left

            else:
                if root.right and root.right.data == x:
                    root.right = self.helper(root.right)
                    break
                else:
                    root = root.right

        return dummy

    def helper(self, root):

        if root.left is None:
            return root.right

        elif root.right is None:
            return root.left

        else:
            rightChild = root.right
            lastRight = self.findLastRight(root.left)

            lastRight.right = rightChild

            return root.left

    def findLastRight(self, root):

        if root.right is None:
            return root

        return self.findLastRight(root.right)    
        
        
        
        
        
        
        
        
        
        
        
        
        
    #     if root is None:
    #         return None

    #     if root.data == x:
    #         return self.helper(root)

    #     curr = root

    #     while curr:
    #         if curr.left and curr.left.data == x:
    #             curr.left = self.helper(curr.left)
    #             break

    #         elif curr.right and curr.right.data == x:
    #             curr.right = self.helper(curr.right)
    #             break

    #         elif x < curr.data:
    #             curr = curr.left

    #         else:
    #             curr = curr.right

    #     return root

    # def helper(self, node):
    #     if node.left is None:
    #         return node.right

    #     elif node.right is None:
    #         return node.left

    #     right_child = node.right
    #     last_right = self.findright(node.left)

    #     last_right.right = right_child

    #     return node.left

    # def findright(self, node):
    #     while node.right:
    #         node = node.right

    #     return node