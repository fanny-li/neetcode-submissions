# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = [] 
        stack = []
        currNode = root

        while currNode or stack: 
            while currNode:
                stack.append(currNode)
                currNode = currNode.left
            currNode = stack.pop()
            res.append(currNode.val)
            currNode = currNode.right
        
        return res

        def inorder(root):
            if not root: # base case root is empty 
                return
            inorder(root.left)
            res.append(root.val)
            inorder(root.right)
        
    