
class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        a = sentence.split()
        ans = []

        for s in a:
            if s.startswith('$') and s[1:].isdigit():
                num = int(s[1:]) * (100 - discount)
                x, y = divmod(num, 100)
                ans.append(f"${x}.{y:02d}")
            else:
                ans.append(s)

        return " ".join(ans)
      