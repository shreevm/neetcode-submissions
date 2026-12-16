"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        clones={}
        clones[node]=Node(node.val)
        queue=deque([node])

        while queue:
            current=queue.popleft()

            for neighbour in current.neighbors:
                if neighbour not in clones:
                    clones[neighbour]=Node(neighbour.val)
                    queue.append(neighbour)
                
                clones[current].neighbors.append(clones[neighbour])

        return clones[node]