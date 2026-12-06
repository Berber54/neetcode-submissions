# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def maxDepth(curr):
            if not curr:
                return 0

            return 1 + max(maxDepth(curr.left), maxDepth(curr.right))

        def helper(curr, res=0):
            if not curr:
                return res

            res = max(res, maxDepth(curr.left) + maxDepth(curr.right))
            return max(helper(curr.left, res), helper(curr.right, res))

        return helper(root)