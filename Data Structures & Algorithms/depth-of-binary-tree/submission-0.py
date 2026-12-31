# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root: 
            return 0
        q = deque()
        q.append((root,1))
        level = 1
        while q: 
            n, l = q.popleft()
            if not n : 
                continue
            q.append((n.left,l+ 1))
            q.append((n.right,l + 1))
            level = l 

        return level

        
        