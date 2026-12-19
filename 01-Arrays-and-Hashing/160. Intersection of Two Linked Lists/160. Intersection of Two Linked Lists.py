1class Solution(object):
2    def getIntersectionNode(self, headA, headB):
3        a, b = headA, headB
4
5        while a != b:
6            a = a.next if a else headB
7            b = b.next if b else headA
8
9        return a