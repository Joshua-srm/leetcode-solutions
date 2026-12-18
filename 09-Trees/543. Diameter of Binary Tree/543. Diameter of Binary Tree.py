1class Solution(object):
2    def diameterOfBinaryTree(self, root):
3        self.ans = 0
4
5        def height(node):
6            if not node:
7                return 0
8
9            l = height(node.left)
10            r = height(node.right)
11
12            self.ans = max(self.ans, l + r)
13            return 1 + max(l, r)
14
15        height(root)
16        return self.ans