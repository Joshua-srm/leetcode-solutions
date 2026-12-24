1class Solution(object):
2    def sortColors(self, nums):
3        l=0
4        m=0
5        h=len(nums)-1
6        while m<=h:
7            if nums[m]==0:
8                nums[l],nums[m]=nums[m],nums[l]
9                l+=1
10                m+=1
11            elif nums[m]==1:
12                m+=1
13            else:
14                nums[m],nums[h]=nums[h],nums[m]
15                h-=1
16        return nums