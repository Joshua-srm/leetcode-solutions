1class Solution(object):
2    def isValid(self, s):
3        st = []
4
5        pairs = {
6            ')': '(',
7            ']': '[',
8            '}': '{'
9        }
10
11        for ch in s:
12            if ch in pairs.values():
13                st.append(ch)
14            else:
15
16                if not st:
17                    return False
18                elif st[-1]!=pairs[ch]:
19                    return False
20                else:
21                    st.pop()
22
23        
24        return not st