1class Solution:
2    def totalFruit(self, fruits: list[int]) -> int:
3        s = {}
4        i = 0
5        mc = 0
6
7        for j in range(len(fruits)):
8            s[fruits[j]] = s.get(fruits[j], 0) + 1
9
10            while len(s) > 2:
11                s[fruits[i]] -= 1
12
13                if s[fruits[i]] == 0:
14                    del s[fruits[i]]
15
16                i += 1
17
18            mc = max(mc, j-i+1)
19
20        return mc