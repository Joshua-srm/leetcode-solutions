1class Solution:
2    def numberOfBeams(self, bank: list[str]) -> int:
3        prev=0
4        t=0
5        for i in bank:
6            k=i.count(1)
7            if k:
8                t+=k*prev
9                prev=k
10        return t
11
12            
13            
14