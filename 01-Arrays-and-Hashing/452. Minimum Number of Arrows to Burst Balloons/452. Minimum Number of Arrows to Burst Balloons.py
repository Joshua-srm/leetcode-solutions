1class Solution:
2    def findMinArrowShots(self, points: list[list[int]]) -> int:
3        points.sort(key=lambda lis:lis[1])
4        arrow=points[0][1]
5        count=1
6        for i in range(1,len(points)):
7            b=points[i]
8            st=b[0]
9            et=b[1]
10            if arrow>=st:
11                continue
12            else:
13                count+=1
14                arrow=et
15        return count