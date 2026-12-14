class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        a = [[0] * n for _ in range(m)]
        ans = 0

        for i in range(m - 1, -1, -1):
            for j in range(n):
                if grid[i][j] == 1:
                    a[i][j] = 1

                    if i + 1 < m and 0 < j < n - 1:
                        if a[i + 1][j - 1] and a[i + 1][j] and a[i + 1][j + 1]:
                            a[i][j] = 1 + min(
                                a[i + 1][j - 1],
                                a[i + 1][j],
                                a[i + 1][j + 1]
                            )

                    ans += a[i][j] - 1

        a = [[0] * n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    a[i][j] = 1

                    if i > 0 and 0 < j < n - 1:
                        if a[i - 1][j - 1] and a[i - 1][j] and a[i - 1][j + 1]:
                            a[i][j] = 1 + min(
                                a[i - 1][j - 1],
                                a[i - 1][j],
                                a[i - 1][j + 1]
                            )

                    ans += a[i][j] - 1

        return ans