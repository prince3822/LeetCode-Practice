
class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        from collections import defaultdict

        a = defaultdict(list)
        b = defaultdict(int)

        for x, y in pairs:
            a[x].append(y)
            b[x] += 1
            b[y] -= 1

        s = pairs[0][0]

        for x in b:
            if b[x] == 1:
                s = x
                break

        st = [s]
        ans = []

        while st:
            x = st[-1]

            if a[x]:
                y = a[x].pop()
                st.append(y)
            else:
                ans.append(st.pop())

        ans.reverse()

        return [[ans[i], ans[i + 1]] for i in range(len(ans) - 1)]
