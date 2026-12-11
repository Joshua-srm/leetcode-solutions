1class Solution(object):
2    def wateringPlants(self, plants, capacity):
3        c=0
4        k=capacity
5        for i in range(len(plants)):
6            if plants[i]<=capacity:
7                capacity-=plants[i]
8                c+=1
9            else:
10                c=c+(i*2)
11                capacity=k
12                capacity-=plants[i]
13                c+=1
14        return c