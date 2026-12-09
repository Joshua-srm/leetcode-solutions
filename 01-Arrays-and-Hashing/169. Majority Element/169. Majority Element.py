1class Solution(object):
2    def majorityElement(self, nums):
3        count = 0
4        candidate = None
5
6        for num in nums:
7            if count == 0:
8                candidate = num
9            count += 1 if num == candidate else -1
10
11        return candidate
12
13