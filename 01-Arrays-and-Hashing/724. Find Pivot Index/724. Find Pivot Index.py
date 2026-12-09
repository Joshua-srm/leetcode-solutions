1class Solution(object):
2    def pivotIndex(self, nums):
3
4        total = sum(nums)
5        left_sum = 0
6
7        for i in range(len(nums)):
8
9            right_sum = total - left_sum - nums[i]
10
11            if left_sum == right_sum:
12                return i
13
14            left_sum += nums[i]
15
16        return -1
17