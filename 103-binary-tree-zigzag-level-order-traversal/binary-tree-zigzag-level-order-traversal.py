# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def zigzagLevelOrder(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        if root is None:
            return []
        result=[]
        q=[]
        q.append(root)

        while q:
            s=len(q)
            level=[]

            for i in range(s):
                curr=q.pop(0)

                level.append(curr.val)
                if curr.left:
                    q.append(curr.left)

                if curr.right:
                    q.append(curr.right)
            if len(result)%2!=0:
                result.append(level[::-1])
            else:
                result.append(level)
        return result