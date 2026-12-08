class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        a = sorted(set(arr))
        b = {}

        for i in range(len(a)):
            b[a[i]] = i + 1

        return [b[num] for num in arr]
     