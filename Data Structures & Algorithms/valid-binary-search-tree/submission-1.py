# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        # run inorder traversal
        # the array must be sorted for it to be a valid binary tree
        nodes = []
        def inorderTraversal(root):
            if not root:
                return
            
            inorderTraversal(root.left)
            nodes.append(root.val)
            inorderTraversal(root.right)
        
        inorderTraversal(root)
        print(nodes)
        
        isSorted = all(nodes[i] < nodes[i + 1] for i in range(len(nodes) - 1))
        return isSorted