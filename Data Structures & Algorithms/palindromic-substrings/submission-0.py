class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        N = len(s)

        def count_palindromes(left: int, right: int):
            """iterates through the string and increases count if it is a palindrome"""
            nonlocal res

            while left >= 0 and right <= N - 1 and s[left] == s[right]:
                res += 1
                left -= 1
                right += 1

        for i in range(N):
            # odd palindromes
            left, right = i, i
            count_palindromes(i, i)

            # even palindromes
            left, right = i, i + 1
            count_palindromes(i, i + 1)

        return res
