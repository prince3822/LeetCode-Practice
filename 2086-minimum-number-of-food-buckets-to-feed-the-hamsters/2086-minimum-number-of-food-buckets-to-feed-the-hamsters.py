class Solution:
    def minimumBuckets(self, street: str) -> int:
        a = list(street)
        n = len(a)
        ans = 0

        for i in range(n):
            if a[i] == 'H':
                if i > 0 and a[i - 1] == 'B':
                    continue

                if i + 1 < n and a[i + 1] == '.':
                    a[i + 1] = 'B'
                    ans += 1

                elif i > 0 and a[i - 1] == '.':
                    a[i - 1] = 'B'
                    ans += 1

                else:
                    return -1

        return ans
