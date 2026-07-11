class Solution:
    def longestPalindrome(self, s: str) -> str:
        N = len(s)
        res = ""

        def iter_palindrome(left: int, right: int):
            nonlocal res
            
            while left >= 0 and right <= N - 1 and s[left] == s[right]:
                if right - left + 1 > len(res):
                    res = s[left:right + 1]
                left -= 1
                right += 1

        for i in range(N):
            # odd length palindromes
            left, right = i, i
            iter_palindrome(left, right)

            # evel length palindromes
            left, right = i, i + 1
            iter_palindrome(left, right)
        
        return res

