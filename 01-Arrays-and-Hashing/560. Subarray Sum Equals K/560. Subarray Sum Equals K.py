1class Solution:
2    def subarraySum(self, nums, k):
3        d = {0: 1}
4        s = 0
5        c = 0
6
7        for i in nums:
8            s += i
9            c += d.get(s-k, 0)
10            d[s] = d.get(s, 0) + 1
11
12        return c