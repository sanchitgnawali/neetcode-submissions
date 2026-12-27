# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque()
        res = []

        q.append(root)

        while q:
            size = len(q)
            level = float('-inf')
            
            for i in range(size):
                node = q.popleft()
                
                if node:
                    level = node.val
                    q.append(node.left)
                    q.append(node.right)
            
            if level != float('-inf'):
                res.append(level)
        
        return res
