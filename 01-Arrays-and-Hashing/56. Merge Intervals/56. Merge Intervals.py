1class Solution:
2    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
3        intervals.sort()
4        res=[]
5        res.append(intervals[0])
6        for i in range(1,len(intervals)):
7            time=intervals[i]
8            st=time[0]
9            et=time[1]
10            prev=res[-1][1]
11            if st<=prev:
12                res[-1][1]=max(prev,et)
13            else:
14                res.append([st,et])
15        return res