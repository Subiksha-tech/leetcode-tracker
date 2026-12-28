# Last updated: 28/12/2026, 14:24:33
1class Solution:
2    def arraySign(self, nums: List[int]) -> int:
3
4        count = 0
5
6        for i in nums:
7
8            if i == 0:
9                return 0
10
11            if i < 0:
12                count += 1
13
14        if count % 2 == 0:
15            return 1
16        else:
17            return -1