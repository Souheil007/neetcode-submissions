# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        return self.dfs(root,root.val)
    def dfs(self,root:TreeNode,maxi:int) -> int:
        if not root :
            return 0 
        if root.val >= maxi :
            maxi = root.val
            return 1 + self.dfs(root.left,maxi) +self.dfs(root.right,maxi)
        return self.dfs(root.left,maxi) +self.dfs(root.right,maxi)
        
        