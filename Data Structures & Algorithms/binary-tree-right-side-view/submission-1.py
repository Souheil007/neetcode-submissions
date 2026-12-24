# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        m = defaultdict(list)
        self.dfs(root,m,0)
        L =[]
        for i in m.values():
            L.append(i[-1])
        return L
        
    def dfs(self, root: Optional[TreeNode],output: dict[int, list[int]],level:int) ->None:
        if not root : 
            return 
        output[level].append(root.val)
        self.dfs(root.left,output,level+1)
        self.dfs(root.right,output,level+1)
        
        