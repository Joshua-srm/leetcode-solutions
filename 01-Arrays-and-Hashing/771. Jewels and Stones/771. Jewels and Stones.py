1class Solution(object):
2    def numJewelsInStones(self, jewels, stones):
3        d = set(stones)
4
5        c = 0
6
7        for i in stones:
8            if i in jewels:
9                c += 1
10
11        return c