class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        a = [[False] * 128 for _ in range(128)]

        for i in range(128):
            a[i][i] = True

        for x, y in mappings:
            a[ord(x)][ord(y)] = True

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            b = True

            for j in range(m):
                if not a[ord(sub[j])][ord(s[i + j])]:
                    b = False
                    break

            if b:
                return True

        return False