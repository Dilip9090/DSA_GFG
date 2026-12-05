''' Binary Tree Node Structure
# Tree Node
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
'''
class BSTIterator:
    def __init__(self, root, reverse):
        self.stack = []
        self.reverse = reverse
        self.pushAll(root)

    def hasNext(self):
        return len(self.stack) > 0

    def next(self):
        node = self.stack.pop()

        if not self.reverse:
            self.pushAll(node.right)
        else:
            self.pushAll(node.left)

        return node.data

    def pushAll(self, node):
        while node:
            self.stack.append(node)

            if self.reverse:
                node = node.right
            else:
                node = node.left

class Solution:
    def findTarget(self, root: 'Node', target: int) -> bool:
        # code here
        if root is None:
            return False

        left = BSTIterator(root, False)
        right = BSTIterator(root, True)

        i = left.next()
        j = right.next()

        while i < j:
            if i + j == target:
                return True

            elif i + j < target:
                if left.hasNext():
                    i = left.next()
                else:
                    break

            else:
                if right.hasNext():
                    j = right.next()
                else:
                    break

        return False