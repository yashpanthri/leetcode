# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
    #     if not root:
    #         return 0
    #     max_dia_through_me = self.depth(root.left) + self.depth(root.right)
    #     return max(self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right))

    # def depth(self, node):
    #     if not node:
    #         return 0
    #     return 1+max(self.depth(node.left), self.depth(node.right))

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        best = 0
        def depth(node):
            nonlocal best
            if not node:
                return 0
            left, right = depth(node.left), depth(node.right)
            best = max(best, left+right)
            return 1 + max(left, right)
        depth(root)
        return best

        depth(root)    