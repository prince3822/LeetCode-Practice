class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        d = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                d[l] += 1
                d[r + 1] -= 1

        ans = 0
        s = 0
        cnt = 0

        for i in range(n):
            s += d[i]

            if s == 0:
                cnt += 1
            else:
                ans += (cnt + 2) // 3
                cnt = 0

        ans += (cnt + 2) // 3

        return ans
      