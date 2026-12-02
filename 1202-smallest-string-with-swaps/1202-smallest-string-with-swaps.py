
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        p = list(range(n))

        def find(x):
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        for a, b in pairs:
            x = find(a)
            y = find(b)
            p[x] = y

        d = {}

        for i in range(n):
            x = find(i)
            if x not in d:
                d[x] = []
            d[x].append(s[i])

        for x in d:
            d[x].sort(reverse=True)

        ans = []

        for i in range(n):
            x = find(i)
            ans.append(d[x].pop())

        return "".join(ans)
      