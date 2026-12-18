1class Solution(object):
2    def searchBST(self, root, val):
3        if root == None:
4            return None
5
6        if root.val == val:
7            return root
8
9        if val < root.val:
10            return self.searchBST(root.left, val)
11        else:
12            return self.searchBST(root.right, val)