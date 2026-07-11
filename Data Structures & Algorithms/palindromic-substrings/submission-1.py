class Solution:
    # Example of manacher's algorithm
    def countSubstrings(self, s: str) -> int:
        # Build s_prime
        s_prime = '#' + '#'.join(s) + '#'
        N = len(s_prime)
        p = [0] * N
        c = 0

        for i in range(N):
            # Figure out from where we can start computing the palindrome
            right_c = c + p[c]
            if i < right_c:
                left = c - p[c]
                mirror_i = left + (right_c - i)
                p[i] = min(right_c - i, p[mirror_i])
            else:
                p[i] = 0

            # determine the left and right pointers
            left, right = i - p[i] - 1, i + p[i] + 1
            
            # extend left and right till s_p[left] == s_p[right]
            while left >= 0 and right <= N - 1 and s_prime[left] == s_prime[right]:
                left -= 1
                right += 1
                p[i] += 1

            # check if the new radius of the palindrome at i > curr max_radius
            right_i = i + p[i]
            if right_i > right_c:
                c = i

        # figure out the left_most and right_most index of palindrom and return the substring
        retval = 0
        for c in p:
            retval += (c + 1) // 2
        return retval
    

