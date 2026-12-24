# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        nodes = []

        def inorderTraversal(root):
            if not root or len(nodes) == k: 
                return
            inorderTraversal(root.left)
            nodes.append(root)
            inorderTraversal(root.right)
        
        inorderTraversal(root)
        return nodes[k - 1].val
        