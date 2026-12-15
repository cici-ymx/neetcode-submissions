# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # need to call .isSameTree() on each child node
        if q == None and p == None:
            return True
        if q == None or p == None:
            return False
        if q.val != p.val: # if root is not the same
            return False
        if self.isSameTree(q.left, p.left) == False:
            return False
        if self.isSameTree(q.right, p.right) == False:
            return False
        return True