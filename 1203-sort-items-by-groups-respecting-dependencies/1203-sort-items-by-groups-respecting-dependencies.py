
class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        a = [[] for _ in range(n)]
        b = [[] for _ in range(m)]
        c = [0] * n
        d = [0] * m

        for i in range(n):
            for j in beforeItems[i]:
                a[j].append(i)
                c[i] += 1

                if group[i] != group[j]:
                    b[group[j]].append(group[i])
                    d[group[i]] += 1

        def topo(graph, degree, size):
            q = deque(i for i in range(size) if degree[i] == 0)
            res = []

            while q:
                x = q.popleft()
                res.append(x)

                for y in graph[x]:
                    degree[y] -= 1
                    if degree[y] == 0:
                        q.append(y)

            return res if len(res) == size else []

        x = topo(a, c[:], n)
        y = topo(b, d[:], m)

        if not x or not y:
            return []

        e = [[] for _ in range(m)]

        for i in x:
            e[group[i]].append(i)

        ans = []

        for i in y:
            ans.extend(e[i])

        return ans
