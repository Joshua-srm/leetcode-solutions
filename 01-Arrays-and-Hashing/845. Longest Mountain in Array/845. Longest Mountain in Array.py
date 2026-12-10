1class Solution(object):
2    def longestMountain(self, arr):
3        n = len(arr)
4        longest = 0
5
6        for i in range(1, n - 1):
7
8            if arr[i - 1] < arr[i] and arr[i] > arr[i + 1]:
9
10                left = i
11                right = i
12
13
14                while left > 0 and arr[left - 1] < arr[left]:
15                    left -= 1
16
17                while right < n - 1 and arr[right] > arr[right + 1]:
18                    right += 1
19
20                longest = max(longest, right - left + 1)
21
22        return longest