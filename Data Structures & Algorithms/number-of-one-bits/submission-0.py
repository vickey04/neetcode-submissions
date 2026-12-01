class Solution:
    def hammingWeight(self, n: int) -> int:
        totalOneBits = 0
        while n != 0:
            if n % 2 == 1:
                totalOneBits += 1
            n = n // 2
        return totalOneBits    