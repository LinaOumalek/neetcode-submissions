# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, nmin, nmax):
            if not node:
                return True
            if not (nmin < node.val< nmax):
                return False
            return dfs(node.left, nmin, node.val) and dfs(node.right, node.val, nmax)
        return dfs(root, float("-inf"), float("inf"))
