# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def maxDepth(curr):
            if not curr:
                return 0
            return 1 + max(maxDepth(curr.left), maxDepth(curr.right))

        def helper(curr):
            if not curr:
                return True
            if abs(maxDepth(curr.left) - maxDepth(curr.right)) > 1:
                return False
            return helper(curr.left) and helper(curr.right)

        return helper(root)