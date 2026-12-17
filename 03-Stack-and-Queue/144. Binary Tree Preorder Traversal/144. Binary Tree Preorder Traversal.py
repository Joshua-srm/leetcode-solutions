1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
9        r=[]
10        def pre(node):
11            if (node==None):
12                return
13            r.append(node.val)
14            pre(node.left)
15            pre(node.right)
16        pre(root)
17        return r