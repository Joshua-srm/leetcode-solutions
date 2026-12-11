1class Solution(object):
2    def minSubArrayLen(self, target, nums):
3        l = 0
4        s = 0
5        ans = float('inf')
6
7        for r in range(len(nums)):
8            s+=nums[r]
9
10            while s>=target:
11                ans=min(ans,r-l+1)
12                s-=nums[l]
13                l+=1
14
15        return ans if ans != float('inf') else 0
16        