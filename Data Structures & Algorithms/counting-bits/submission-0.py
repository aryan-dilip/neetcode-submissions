class Solution:
    def countBits(self, n: int) -> List[int]:
        def countOnes(i: int) -> int:
            ones = 0
            while i:
                i &= i - 1
                ones += 1
            return ones

        retval = []
        for i in range(n + 1):
            retval.append(countOnes(i))
        return  retval
        