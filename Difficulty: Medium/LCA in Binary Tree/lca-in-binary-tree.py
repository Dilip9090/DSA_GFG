''' Structure of binary tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def lca(self, root, n1, n2):
        # code here
        if root is None:
            return None

        if root.data == n1 or root.data == n2:
            return root

        left = self.lca(root.left, n1, n2)
        right = self.lca(root.right, n1, n2)

        if left is not None and right is not None:
            return root

        if left is not None:
            return left

        return right
    
    
    
    
    #     arr1 = []
    #     arr2 = []

    #     if root is None:
    #         return None

    #     self.findarr(root, n1, arr1)
    #     self.findarr(root, n2, arr2)

    #     ans = None

    #     for i in range(min(len(arr1), len(arr2))):
    #         if arr1[i] == arr2[i]:
    #             ans = arr1[i]
    #         else:
    #             break

    #     if ans is None:
    #         return None

    #     return self.findnode(root, ans)

    # def findarr(self, node, n1, arr):
    #     if node is None:
    #         return False

    #     arr.append(node.data)

    #     if node.data == n1:
    #         return True

    #     if self.findarr(node.left, n1, arr):
    #         return True

    #     if self.findarr(node.right, n1, arr):
    #         return True

    #     arr.pop()
    #     return False

    # def findnode(self, node, x):
    #     if node is None:
    #         return None

    #     if node.data == x:
    #         return node

    #     left = self.findnode(node.left, x)

    #     if left:
    #         return left

    #     return self.findnode(node.right, x)    