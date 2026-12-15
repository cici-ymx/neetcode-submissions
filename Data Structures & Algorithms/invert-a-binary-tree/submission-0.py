# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
     # switching one node   
        
     # calling on each node
        if root != None:
            x = root.left # flips the top node
            y = root.right
            root.left = y
            root.right = x 
            self.invertTree(root.right) # calls on the right node
            self.invertTree(root.left) # calls on the left node
            return root
        return None
        
        
