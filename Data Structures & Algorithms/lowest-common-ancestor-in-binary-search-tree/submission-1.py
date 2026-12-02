# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        while root:
            # If root node is bigger than both q and p then we search the left, as p and q must be in the left side of BST
            if p.val > root.val and q.val > root.val:
                root = root.right

            # If root node is smaller than both q and p then we search the right, as p and q must be in the left side of BST
            elif p.val < root.val and q.val < root.val:
                root = root.left

            # Return root
            else:
                return root
        