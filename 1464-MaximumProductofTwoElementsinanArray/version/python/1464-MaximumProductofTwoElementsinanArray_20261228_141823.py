# Last updated: 28/12/2026, 14:18:23
1class Solution:
2    def maxProduct(self, nums: List[int]) -> int:
3
4        nums.sort()
5
6        a = nums[-1]
7        b = nums[-2]
8
9        return (a - 1) * (b - 1) 