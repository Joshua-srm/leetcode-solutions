1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def isSymmetric(self, root: TreeNode | None) -> bool:
9
10        def check(p, q):
11            if p == None and q == None:
12                return True
13
14            if p == None or q == None:
15                return False
16
17            if p.val != q.val:
18                return False
19
20            return check(p.left, q.right) and check(p.right, q.left)
21
22        return check(root.left, root.right) if root else True