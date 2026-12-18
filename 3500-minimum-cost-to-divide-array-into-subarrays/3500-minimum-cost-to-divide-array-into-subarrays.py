class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        a = [0] * (n + 1)
        b = [0] * (n + 1)

        for i in range(n):
            a[i + 1] = a[i] + nums[i]
            b[i + 1] = b[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                x = a[j + 1] * (b[j + 1] - b[i])
                y = k * (b[n] - b[i])
                dp[i] = min(dp[i], x + y + dp[j + 1])

        return dp[0]
        