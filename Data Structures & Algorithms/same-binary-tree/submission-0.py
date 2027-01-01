# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        p_q = deque()
        q_q = deque()
        if not p and not q:
            return True
        elif p and q:
            p_q.append(p)
            q_q.append(q)
        else:
            return False
        
        while p_q and q_q:
            if len(p_q) != len(q_q):
                return False
            for _ in range(len(p_q)):
                n_p = p_q.popleft()
                n_q = q_q.popleft()
                if not n_p and not n_q:
                    continue
                if not n_p or not n_q:
                    return False
                if n_p.val != n_q.val:
                    return False
                    
                p_q.append(n_p.left)
                q_q.append(n_q.left)
                p_q.append(n_p.right)
                q_q.append(n_q.right)

        return True