class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        a = sum(nums)
        b = 0
        ans = float('inf')
        idx = 0

        for i in range(n):
            b += nums[i]
            a -= nums[i]

            x = b // (i + 1)
            y = a // (n - i - 1) if i < n - 1 else 0

            c = abs(x - y)

            if c < ans:
                ans = c
                idx = i

        return idx
     