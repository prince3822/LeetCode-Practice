class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        a = []
        b = []

        for num in nums:
            if num % 2 == 0:
                a.append(num)
            else:
                b.append(num)

        return a + b
      