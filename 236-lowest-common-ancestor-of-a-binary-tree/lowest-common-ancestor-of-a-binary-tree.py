# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root:
            return None
        if root is p or root is q:
            return root
        from_left = self.lowestCommonAncestor(root.left, p , q)
        from_right = self.lowestCommonAncestor(root.right, p , q)

        if from_left and from_right:
            return root
        return from_left or from_right