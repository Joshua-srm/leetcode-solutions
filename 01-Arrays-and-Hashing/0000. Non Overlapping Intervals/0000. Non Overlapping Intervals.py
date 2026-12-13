1class Solution:
2    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
3        intervals.sort(key=lambda lis : lis[1])
4        k=intervals[0]
5        f=k[0];s=k[1];c=0
6        for i in range(1,len(intervals)):
7            f1=intervals[i][0]
8            s1=intervals[i][1]
9            if f1>=s:
10                s=s1
11            else:
12                c+=1
13        return c
14
15
16
17            