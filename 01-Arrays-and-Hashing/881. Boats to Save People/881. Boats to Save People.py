1class Solution(object):
2    
3    def numRescueBoats(self, people, limit):
4        l = sorted(people, reverse=True)
5        c = 0
6
7        i = 0
8        j = len(l) - 1
9
10        while i <= j:
11            if l[i] + l[j] <= limit:
12                j -= 1
13            i += 1
14            c += 1
15
16        return c