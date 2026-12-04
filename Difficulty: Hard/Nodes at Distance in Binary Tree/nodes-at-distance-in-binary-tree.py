'''
Structure of Binary Tree Node
 class Node:
     def __init__(self, val):
         self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def kDistanceNodes(self, root, target, k):
        # code here
        if root is None:
            return []

        parent = {}
        q = deque([root])
        target_node = None

        while q:
            node = q.popleft()

            if node.data == target:
                target_node = node

            if node.left:
                parent[node.left] = node
                q.append(node.left)

            if node.right:
                parent[node.right] = node
                q.append(node.right)

        if target_node is None:
            return []

        q = deque([target_node])
        visited = {target_node}
        level = 0

        while q and level < k:
            size = len(q)

            for i in range(size):
                node = q.popleft()

                for neighbour in (node.left, node.right, parent.get(node)):
                    if neighbour and neighbour not in visited:
                        visited.add(neighbour)
                        q.append(neighbour)

            level += 1

        return sorted([node.data for node in q])