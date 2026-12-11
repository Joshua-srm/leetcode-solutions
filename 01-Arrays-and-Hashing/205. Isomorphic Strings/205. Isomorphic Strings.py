1class Solution(object):
2    def isIsomorphic(self, s, t):
3
4        d1 = {}
5        d2 = {}
6
7        for i in range(len(s)):
8
9            a = s[i]
10            b = t[i]
11
12            if a in d1:
13                if d1.get(a)!=b:
14                    return False
15
16            else:
17                d1[a] = b
18
19            if b in d2:
20                if d2.get(b)!=a:
21                    return False
22
23            else:
24                d2[b] = a
25
26        return True
27        