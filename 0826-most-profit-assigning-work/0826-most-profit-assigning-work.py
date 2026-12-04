class Solution:
    def maxProfitAssignment(self, difficulty: List[int], profit: List[int], worker: List[int]) -> int:
        a = sorted(zip(difficulty, profit))
        worker.sort()

        ans = 0
        mx = 0
        j = 0

        for i in worker:
            while j < len(a) and a[j][0] <= i:
                mx = max(mx, a[j][1])
                j += 1

            ans += mx

        return ans