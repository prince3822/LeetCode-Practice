class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = sorted(nums, key=abs, reverse=True)
        return abs(a[0]) * abs(a[1]) * 100000     