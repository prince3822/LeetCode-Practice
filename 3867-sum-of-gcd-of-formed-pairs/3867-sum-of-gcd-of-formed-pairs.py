from math import gcd
from typing import List

class Solution:
    def gcdSum(self, nums: List[int]) -> int:
        a = []
        mx = 0

        for x in nums:
            mx = max(mx, x)
            a.append(gcd(x, mx))

        a.sort()

        ans = 0
        n = len(a)

        for i in range(n // 2):
            ans += gcd(a[i], a[n - 1 - i])

        return ans     