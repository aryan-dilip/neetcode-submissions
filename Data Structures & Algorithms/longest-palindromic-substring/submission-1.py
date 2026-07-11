class Solution:
    def longestPalindrome(self, s: str) -> str:
        s_prime = '#' + '#'.join(s) + '#'
        N = len(s_prime)
        center = 0
        palin = [0] * N

        for i in range(N):
            right_c = center + palin[center]
            if i < right_c:
                left_c = center - palin[center]
                mirror_i = left_c + (right_c - i)
                palin[i] = min(palin[mirror_i], right_c - i)
            else:
                palin[i] = 0

            left, right = i - palin[i] - 1, i + palin[i] + 1
            while left >= 0 and right < N and s_prime[left] == s_prime[right]:
                left -= 1
                right += 1
                palin[i] += 1

            right_i = i + palin[i]
            if right_c < right_i:
                center = i

        retval = ""
        for i in range(N):
            left_c = i - palin[i]
            right_c = i + palin[i]
            tmp = s_prime[left_c: right_c].replace('#', '')
            if len(retval) < len(tmp):
                retval = tmp
        return retval
