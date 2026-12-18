1class Solution(object):
2    def findMiddleIndex(self, nums):
3        total = sum(nums)
4        left_sum = 0
5
6        for i in range(len(nums)):
7
8            right_sum = total - left_sum - nums[i]
9
10            if left_sum == right_sum:
11                return i
12
13            left_sum += nums[i]
14
15        return -1