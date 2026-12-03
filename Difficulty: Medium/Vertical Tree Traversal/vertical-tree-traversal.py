''' Structure of binary tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
from collections import deque
import heapq
class Solution:
    def verticalOrder(self, root): 
        # code here
        ans = []

        if root is None:
            return ans

        mp = {}
        q = deque([(root, 0)])

        while q:
            node, x = q.popleft()

            if x not in mp:
                mp[x] = []

            mp[x].append(node.data)

            if node.left:
                q.append((node.left, x - 1))

            if node.right:
                q.append((node.right, x + 1))

        for x in sorted(mp):
            ans.append(mp[x])

        return ans