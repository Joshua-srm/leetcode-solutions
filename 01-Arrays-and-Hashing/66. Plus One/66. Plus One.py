1class Solution(object):
2    def plusOne(self, digits):
3        for i in range(len(digits)-1,-1,-1):
4            if digits[i]<9:
5                digits[i]=digits[i]+1
6                break
7            else:
8                digits[i]=0
9        else:
10            digits.insert(0,1)
11        return digits
12