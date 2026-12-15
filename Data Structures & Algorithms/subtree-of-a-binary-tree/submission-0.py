# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# gen idea: check each node in root if subRoot is the same as any subtree

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
    # makes sure the node of root is the same as subroot
        if root == None:
            return False
        if self.isSametree(root, subRoot) is True: # match at root
            return True
        if self.isSubtree(root.right, subRoot) is True or self.isSubtree(root.left, subRoot) is True: # as long as subRoot is the same as one side of root
            return True
        return False

    def isSametree(self, node_root, subRoot):
    # check if the subtree rooted at node_root is identical to subRoot
        if node_root == None and subRoot == None:
            return True
        if node_root == None or subRoot == None: # bc cant .val None
            return False
        if node_root.val != subRoot.val:
            return False
        if self.isSametree(node_root.right, subRoot.right) is True and self.isSametree(node_root.left, subRoot.left) is True:
            return True
        return False