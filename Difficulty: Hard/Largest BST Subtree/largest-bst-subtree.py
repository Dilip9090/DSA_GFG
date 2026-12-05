''' 
Structure of a Binary Search Tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def largestBst(self, root: 'Node') -> int:
        # Your code here
        mini, maxi, size = self.solve(root)
        return size

    def solve(self, root):
        if root is None:
            return float('inf'), float('-inf'), 0

        left_min, left_max, left_size = self.solve(root.left)
        right_min, right_max, right_size = self.solve(root.right)

        if left_max < root.data < right_min:

            mini = min(root.data, left_min)
            maxi = max(root.data, right_max)
            size = left_size + right_size + 1

            return mini, maxi, size

        size = max(left_size, right_size)

        return float('-inf'), float('inf'), size        
    
    
    
    #     return self.largestBSTSubtreeHelper(root)[2]

    # def largestBSTSubtreeHelper(self, root):
    #     if root is None:
    #         return (float('inf'), float('-inf'), 0)

    #     left = self.largestBSTSubtreeHelper(root.left)
    #     right = self.largestBSTSubtreeHelper(root.right)

    #     if left[1] < root.data and root.data < right[0]:
    #         return (
    #             min(root.data, left[0]),
    #             max(root.data, right[1]),
    #             left[2] + right[2] + 1
    #         )

    #     return (
    #         float('-inf'),
    #         float('inf'),
    #         max(left[2], right[2])
    #     )
    
    
    #     return self.solve(root)[2]

    # def solve(self, root):
    #     if root is None:
    #         return (float('inf'), float('-inf'), 0)

    #     left = self.solve(root.left)
    #     right = self.solve(root.right)

    #     if left[1] < root.data < right[0]:
    #         mini = min(root.data, left[0])
    #         maxi = max(root.data, right[1])
    #         size = left[2] + right[2] + 1

    #         return (mini, maxi, size)

    #     return (
    #         float('-inf'),
    #         float('inf'),
    #         max(left[2], right[2])
    #     )    