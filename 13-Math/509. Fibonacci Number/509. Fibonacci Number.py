1class Solution(object):
2    def fib(self, n):
3        if n<=1:
4            return n
5        dp=[0]*(n+1)
6        dp[0]=0
7        dp[1]=1
8        for i in range(2,n+1):
9            dp[i]=dp[i-1]+dp[i-2]
10        return dp[n]