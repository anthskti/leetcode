# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # output: right most leveled viewable number in an array. 
        # we need an array for our output
        # since we're working w trees, i think dfs or bfs would work here the best
        # going with bfs, we can make a queue, where we read the last element
        # we need the height, so once we pop, we have to initalize the remaining queue every layer
        
        if not root:
            return []

        res = [] 

        queue = deque([root])
        remaining = 1
        while queue:
            node = queue.popleft()
            
            remaining -= 1
            if node.left:
                queue.append(node.left)
            
            if node.right:
                queue.append(node.right)

            if remaining == 0:
                res.append(node.val)
                remaining = len(queue)

        return res