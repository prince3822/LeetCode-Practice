from bisect import bisect_right
from typing import List

class Solution:
    def gcdValues(self, nums: List[int], queries: List[int]) -> List[int]:
        mx = max(nums)
        a = [0] * (mx + 1)

        for x in nums:
            a[x] += 1

        b = [0] * (mx + 1)

        for i in range(mx, 0, -1):
            c = 0

            for j in range(i, mx + 1, i):
                c += a[j]
                b[i] -= b[j]

            b[i] += c * (c - 1) // 2

        for i in range(1, mx + 1):
            b[i] += b[i - 1]

        return [bisect_right(b, q) for q in queries]      