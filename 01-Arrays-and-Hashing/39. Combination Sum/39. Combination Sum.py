1class Solution(object):
2    def combinationSum(self, candidates, target):
3        res = []
4
5        def backtrack(start, path, total):
6            if total == target:
7                res.append(path[:])
8                return
9            if total > target:
10                return
11
12            for i in range(start, len(candidates)):
13                backtrack(i, path + [candidates[i]], total + candidates[i])
14
15        backtrack(0, [], 0)
16        return res