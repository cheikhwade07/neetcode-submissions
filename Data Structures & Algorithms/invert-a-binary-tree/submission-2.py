# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        def dfs(node): 
            if not node:
                return
            elif not node.left and not node.right:
                return 
            else:
                o_g_left = node.left
                o_g_right = node.right
                if o_g_left:
                    node.right = o_g_left
                    dfs(node.right)
                else:
                    node.right = None
                if o_g_right:
                    node.left = o_g_right
                    dfs(node.left)
                else:
                    node.left = None
                return 
                
                    
             

        dfs(root)
        return root
        