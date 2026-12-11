class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        a = [-1] * n
        b = [-1] * n

        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                break

            a[i] = j
            j += 1

        if a[n - 1] != -1:
            return True

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                break

            b[i] = j
            j -= 1

        for i in range(n):
            left = -1 if i == 0 else a[i - 1]
            right = m if i == n - 1 else b[i + 1]

            if left != -1 or i == 0:
                if right != -1 and right - left > 1:
                    return True

        return False