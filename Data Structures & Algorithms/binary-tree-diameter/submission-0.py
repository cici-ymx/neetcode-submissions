# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def height(self, root):
        if root is None:
            return 0
        return max(self.height(root.right), self.height(root.left)) + 1
        # height is the number of nodes you step on
   
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        d_max = 0
        if root != None:
            left_height = self.height(root.left) # call functions on self
            right_height = self.height(root.right) 
            d = left_height + right_height
            d_max = max(d, self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right)) 
        return d_max
            