class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)

        res = r

        def time_to_eat(k):
            retval = 0
            for p in piles:
                retval += math.ceil(p / k)
            return retval

        while l <= r:
            m = (l + r) // 2

            time_taken = time_to_eat(m)

            if time_taken <= h:
                res = min(res, m)
                r = m - 1
            else:
                l = m + 1

        return res
