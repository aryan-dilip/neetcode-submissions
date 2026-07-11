class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        R = -1
        for pile in piles:
            R = max(R, pile)

        L = 1
        retval = -1

        while L <= R:
            M = (L + R) // 2

            # compute hours
            hours = self.calculate_hours(piles, M)
            if hours <= h:
                # let's try to eat less
                R = M - 1
                retval = M
            else:
                L = M + 1

        return retval



    def calculate_hours(self, piles: List[int], rate: int) -> int:
        hours_required = 0

        for pile in piles:
            hours_required += math.ceil(pile/rate)

        return hours_required