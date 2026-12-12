1class Solution:
2    def mySqrt(self, x: int) -> int:
3        if x == 0:
4            return 0
5
6        r = 1
7        for i in range(1, x):
8            if i*i > x:
9                return r
10            r = i
11
12        return r