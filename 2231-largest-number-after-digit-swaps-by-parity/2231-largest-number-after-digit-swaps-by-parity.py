
class Solution:
    def largestInteger(self, num: int) -> int:
        a = list(str(num))
        b = sorted([int(x) for x in a if int(x) % 2 == 0], reverse=True)
        c = sorted([int(x) for x in a if int(x) % 2 == 1], reverse=True)

        i = j = 0

        for k in range(len(a)):
            if int(a[k]) % 2 == 0:
                a[k] = str(b[i])
                i += 1
            else:
                a[k] = str(c[j])
                j += 1

        return int("".join(a))
