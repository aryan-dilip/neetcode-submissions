class Solution:
    # Example of manacher's algorithm
    def countSubstrings(self, s: str) -> int:
        N, count = len(s), 0

        for i in range(N):
            # odd palindromes
            l, r = i, i
            while l >= 0 and r < N and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1
            
            # even palindromes
            l, r = i, i + 1
            while l >= 0 and r < N and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1

        return count


