class Solution:
    def myPow(self, x: float, n: int) -> float:
        pow_map = {}
        def recur(curr_pow: int):
            if curr_pow in pow_map:
                return pow_map[curr_pow]

            if curr_pow == 0:
                return 1
            elif curr_pow == 1:
                return x

            half_val = recur(curr_pow // 2)
            if curr_pow % 2 == 1:
                retval = x * half_val * half_val
            else:
                retval = half_val * half_val

            pow_map[curr_pow] = retval
            return retval

        abs_pow = recur(abs(n))
        return (1/abs_pow) if n < 0 else abs_pow
            