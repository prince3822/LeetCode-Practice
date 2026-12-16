class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        a = [1] * n
        b = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                a[i] = a[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                b[i] = b[i + 1] + 1

        ans = max(a)

        for i in range(n):
            x = a[i - 1] if i > 0 else 0
            y = b[i + 1] if i < n - 1 else 0

            if i > 0 and i < n - 1 and nums[i - 1] > nums[i + 1]:
                ans = max(ans, x + 1, y + 1)
            else:
                ans = max(ans, x + y + 1)

        return ans     