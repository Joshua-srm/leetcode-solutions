1class Solution(object):
2    def canPlaceFlowers(self, flowerbed, n):
3        c = 0
4
5        for i in range(len(flowerbed)):
6            if flowerbed[i] == 0:
7                left = (i == 0 or flowerbed[i-1] == 0)
8                right = (i == len(flowerbed)-1 or flowerbed[i+1] == 0)
9
10                if left and right:
11                    flowerbed[i] = 1
12                    c += 1
13
14        return c >= n