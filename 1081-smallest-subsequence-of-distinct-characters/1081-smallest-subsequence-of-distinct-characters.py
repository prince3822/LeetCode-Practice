class Solution:
    def smallestSubsequence(self, s: str) -> str:
        a = []
        b = set()
        c = {}

        for x in s:
            c[x] = c.get(x, 0) + 1

        for x in s:
            c[x] -= 1

            if x in b:
                continue

            while a and a[-1] > x and c[a[-1]] > 0:
                b.remove(a.pop())

            a.append(x)
            b.add(x)

        return ''.join(a)     