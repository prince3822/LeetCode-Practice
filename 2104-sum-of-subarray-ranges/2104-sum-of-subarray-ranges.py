from typing import List
from operator import lt, gt

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        def fn(op):
            ans = 0
            stack = []
            for i in range(len(nums) + 1):
                while stack and (i == len(nums) or op(nums[stack[-1]], nums[i])):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    ans += nums[mid] * (i - mid) * (mid - left)
                stack.append(i)
            return ans

        return fn(lt) - fn(gt)
        