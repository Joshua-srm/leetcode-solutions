1class Solution(object):
2    def findPeakElement(self, nums):
3        for i in range(len(nums)):
4            if (i == 0 or nums[i] > nums[i-1]) and (i == len(nums)-1 or nums[i] > nums[i+1]):
5                return i