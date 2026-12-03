''' Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def zigZagTraversal(self, root):
        # code here
        result = []

        if root is None:
            return result

        q = deque([root])
        leftToRight = True

        while q:
            size = len(q)
            row = [0] * size

            for i in range(size):
                node = q.popleft()

                if leftToRight:
                    index = i
                else:
                    index = size - 1 - i

                row[index] = node.data

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            leftToRight = not leftToRight
            result.extend(row)

        return result