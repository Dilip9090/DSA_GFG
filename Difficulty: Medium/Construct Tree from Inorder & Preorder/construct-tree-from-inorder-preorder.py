'''  Structure of a Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def buildTree(self, inorder, preorder):
        # code here
        inMap = {}

        for i in range(len(inorder)):
            inMap[inorder[i]] = i

        return self.build(preorder, 0, len(preorder)-1,
                          inorder, 0, len(inorder)-1, inMap)

    def build(self, preorder, preStart, preEnd,
              inorder, inStart, inEnd, inMap):

        if preStart > preEnd or inStart > inEnd:
            return None

        root = Node(preorder[preStart])

        inRoot = inMap[root.data]
        numsLeft = inRoot - inStart

        root.left = self.build(
            preorder,
            preStart + 1,
            preStart + numsLeft,
            inorder,
            inStart,
            inRoot - 1,
            inMap
        )

        root.right = self.build(
            preorder,
            preStart + numsLeft + 1,
            preEnd,
            inorder,
            inRoot + 1,
            inEnd,
            inMap
        )

        return root    