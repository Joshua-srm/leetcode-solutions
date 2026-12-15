1# Definition for singly-linked list.
2# class ListNode(object):
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution(object):
7    def middleNode(self, head):
8        nodes=head
9        nodef=head
10        while nodef and nodef.next:
11            nodes=nodes.next
12            nodef=nodef.next.next
13        return nodes
14        