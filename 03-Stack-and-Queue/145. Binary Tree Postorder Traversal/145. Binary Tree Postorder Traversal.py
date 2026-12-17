1class Solution:
2    def postorderTraversal(self, root):
3        l = []
4
5        def post(node):
6            if node is None:
7                return
8
9            post(node.left)
10            post(node.right)
11            l.append(node.val)
12
13        post(root)
14        return l