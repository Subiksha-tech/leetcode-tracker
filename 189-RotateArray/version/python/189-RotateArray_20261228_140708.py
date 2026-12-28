# Last updated: 28/12/2026, 14:07:08
1class Solution:
2    def rotate(self, nums: list[int], k: int) -> None:
3
4        n = len(nums)
5
6        k = k % n
7
8        nums.reverse()
9
10        nums[:k] = reversed(nums[:k])
11
12        nums[k:] = reversed(nums[k:])
13        