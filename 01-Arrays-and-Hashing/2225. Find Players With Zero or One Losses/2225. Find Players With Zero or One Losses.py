1class Solution:
2    def findWinners(self, matches):
3        losses = {}
4        players = set()
5
6        for w, l in matches:
7            players.add(w)
8            players.add(l)
9
10            losses[l] = losses.get(l, 0) + 1
11
12        zero = []
13        one = []
14
15        for p in players:
16            if losses.get(p, 0) == 0:
17                zero.append(p)
18            elif losses.get(p, 0) == 1:
19                one.append(p)
20
21        return [sorted(zero), sorted(one)]