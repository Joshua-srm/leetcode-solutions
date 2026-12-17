1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
9        l = []
10
11        def post(node):
12            if node is None:
13                return
14            post(node.left)
15            l.append(node.val)
16            post(node.right)
17            
18
19        post(root)
20        return l