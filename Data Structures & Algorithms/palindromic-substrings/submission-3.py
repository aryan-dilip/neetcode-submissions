class Solution:
    def countSubstrings(self, s: str) -> int:
        s_prime = '#' + '#'.join(s) + '#'
        N = len(s_prime)
        palin = [0] * N
        center = 0

        for i in range(N):
            right_c = center + palin[center]
            if i < right_c:
                left_c = center - palin[center]
                mirror_i = left_c + (right_c - i)
                palin[i] = min(palin[mirror_i], right_c - i)
            else:
                palin[i] = 0

            left, right = i - palin[i], i + palin[i]

            while left >= 0 and right < N and s_prime[left] == s_prime[right]:
                left -= 1
                right += 1
                palin[i] += 1

            right_i = i + palin[i]
            if right_i > right_c:
                center = i

        retval = 0
        for size in palin:
            retval += (size // 2)

        return retval