from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = collections.deque()
        res = []
        q.append(root)

        while q:

            level_size = len(q)
            sub = []

            for i in range(level_size):
                node = q.popleft()


                sub.append(node.val)
                left, right = node.left, node.right
                if left:
                    q.append(left)
                if right:
                    q.append(right)

            res.append(sub)


        return res



                
                






            


            





        

            
    
        