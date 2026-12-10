1class Solution(object):
2
3    def merge(self, nums1, m, nums2, n):
4        nums1[m:]=nums2[:n]
5        nums1.sort()
6        return nums1